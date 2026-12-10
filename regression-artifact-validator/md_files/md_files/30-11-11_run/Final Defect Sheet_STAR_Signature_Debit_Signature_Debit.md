# Run Set 30-11-2026: Defect Sheet (STAR Signature Debit Signature Debit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) (447 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data>) (764 files)

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4** (rules: ATL105 v2026-5 compendium)

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

**Main:** `atl105-full-generated-b183d92acd`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `star_signature_debit_signature_debit:main:20261201-155543-f46dc8` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 22 · FAIL 425

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md>) · easy-read: [STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md>)

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`).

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

1-8

</td>
<td align="left" valign="top">

**Test data findings**: confirmed examples and checker-reported issues awaiting review

</td>
<td align="left" valign="top">

Generator team fixes confirmed data defects; reviewer confirms the remaining findings

</td>
</tr>
<tr>
<td align="left" valign="top">

9-11

</td>
<td align="left" valign="top">

**Test design / labelling findings**: test objectives, response expectations or citations

</td>
<td align="left" valign="top">

Generator team fixes confirmed TC issues; SME settles unresolved expectations

</td>
</tr>
<tr>
<td align="left" valign="top">

12-22

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the available evidence, or waiting for BUYPASS / SME

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Validator (framework) findings rejected**: the checker wrongly classified the reviewed example

</td>
<td align="left" valign="top">

Framework owners / reviewers (no test-data change for the rejected finding)

</td>
</tr>
</tbody>
</table>

**Coverage of the main report:** the current finalized findings and recorded review items are mapped to the sheet rows below.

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

§ Main: all 11 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-11

</td>
</tr>
<tr>
<td align="left" valign="top">

Field-level validation limitations

</td>
<td align="left" valign="top">

none reported

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (11 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

12-22

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

23

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 6 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `star_signature_debit_signature_debit@20261201-155543-f46dc8`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

✅ = a stated check was verified, or an intended negative / documented setup is preserved; ❌ = a confirmed defect; ⚠️ = unconfirmed finding or SME/client evidence awaited; ❌→✅ = the recorded finding was rejected. A tick on one check does not certify every field or every TC in the group.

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

1

</td>
<td align="left" valign="top">

**161 TCs** (Main)<br>TC-047892 → TD-TC-047892.step1.purchase.json, TD-TC-047892.step2.reversal.json<br>TC-047893 → TD-TC-047893.step1.purchase.json, TD-TC-047893.step2.reversal.json<br>TC-047894 → TD-TC-047894.step1.purchase.json, TD-TC-047894.step2.timeout-reversal.json<br>TC-047895 → TD-TC-047895.step1.purchase.json, TD-TC-047895.step2.timeout-reversal.json<br>TC-047899 → TD-TC-047899.step1.purchase.json, TD-TC-047899.step2.reversal.json<br>TC-047900 → TD-TC-047900.step1.purchase.json, TD-TC-047900.step2.timeout-reversal.json<br>TC-047901 → TD-TC-047901.step1.purchase.json, TD-TC-047901.step2.timeout-reversal.json, TD-TC-047901.step3.timeout-reversal.json<br>TC-047902 → TD-TC-047902.step1.purchase.json, TD-TC-047902.step2.timeout-reversal.json<br>TC-047903 → TD-TC-047903.step1.purchase.json, TD-TC-047903.step2.timeout-reversal.json<br>TC-047904 → TD-TC-047904.step1.purchase.json, TD-TC-047904.step2.timeout-reversal.json<br>TC-047905 → TD-TC-047905.step1.purchase.json, TD-TC-047905.step2.timeout-reversal.json, TD-TC-047905.step3.timeout-reversal.json, TD-TC-047905.step4.timeout-reversal.json<br>TC-047906 → TD-TC-047906.step1.purchase.json, TD-TC-047906.step2.reversal.json, TD-TC-047906.step3.totals.json<br>TC-047928 → TD-TC-047928.step1.purchase.json, TD-TC-047928.step2.reversal.json<br>TC-047929 → TD-TC-047929.step1.purchase.json, TD-TC-047929.step2.reversal.json<br>TC-047930 → TD-TC-047930.step1.purchase.json, TD-TC-047930.step2.timeout-reversal.json<br>TC-047931 → TD-TC-047931.step1.purchase.json, TD-TC-047931.step2.timeout-reversal.json<br>TC-047936 → TD-TC-047936.step1.purchase.json, TD-TC-047936.step2.reversal.json<br>TC-047937 → TD-TC-047937.step1.purchase.json, TD-TC-047937.step2.timeout-reversal.json<br>TC-047938 → TD-TC-047938.step1.purchase.json, TD-TC-047938.step2.timeout-reversal.json, TD-TC-047938.step3.timeout-reversal.json<br>TC-047939 → TD-TC-047939.step1.purchase.json, TD-TC-047939.step2.timeout-reversal.json<br>TC-047940 → TD-TC-047940.step1.purchase.json, TD-TC-047940.step2.timeout-reversal.json<br>TC-047941 → TD-TC-047941.step1.purchase.json, TD-TC-047941.step2.timeout-reversal.json<br>TC-047942 → TD-TC-047942.step1.purchase.json, TD-TC-047942.step2.timeout-reversal.json, TD-TC-047942.step3.timeout-reversal.json, TD-TC-047942.step4.timeout-reversal.json<br>TC-047943 → TD-TC-047943.step1.purchase.json, TD-TC-047943.step2.reversal.json, TD-TC-047943.step3.totals.json<br>TC-047951 → TD-TC-047951.step1.purchase.json, TD-TC-047951.step2.reversal.json<br>TC-047963 → TD-TC-047963.step1.purchase.json, TD-TC-047963.step2.reversal.json<br>TC-047964 → TD-TC-047964.step1.purchase.json, TD-TC-047964.step2.reversal.json<br>TC-047965 → TD-TC-047965.step1.purchase.json, TD-TC-047965.step2.timeout-reversal.json<br>TC-047966 → TD-TC-047966.step1.purchase.json, TD-TC-047966.step2.timeout-reversal.json<br>TC-047970 → TD-TC-047970.step1.purchase.json, TD-TC-047970.step2.reversal.json<br>TC-047971 → TD-TC-047971.step1.purchase.json, TD-TC-047971.step2.timeout-reversal.json<br>TC-047972 → TD-TC-047972.step1.purchase.json, TD-TC-047972.step2.timeout-reversal.json, TD-TC-047972.step3.timeout-reversal.json<br>TC-047973 → TD-TC-047973.step1.purchase.json, TD-TC-047973.step2.timeout-reversal.json<br>TC-047974 → TD-TC-047974.step1.purchase.json, TD-TC-047974.step2.timeout-reversal.json<br>TC-047975 → TD-TC-047975.step1.purchase.json, TD-TC-047975.step2.timeout-reversal.json<br>TC-047976 → TD-TC-047976.step1.purchase.json, TD-TC-047976.step2.timeout-reversal.json, TD-TC-047976.step3.timeout-reversal.json, TD-TC-047976.step4.timeout-reversal.json<br>TC-047977 → TD-TC-047977.step1.purchase.json, TD-TC-047977.step2.reversal.json, TD-TC-047977.step3.totals.json<br>TC-048002 → TD-TC-048002.step1.purchase.json, TD-TC-048002.step2.reversal.json<br>TC-048003 → TD-TC-048003.step1.purchase.json, TD-TC-048003.step2.reversal.json<br>TC-048004 → TD-TC-048004.step1.purchase.json, TD-TC-048004.step2.timeout-reversal.json<br>TC-048005 → TD-TC-048005.step1.purchase.json, TD-TC-048005.step2.timeout-reversal.json<br>TC-048009 → TD-TC-048009.step1.purchase.json, TD-TC-048009.step2.reversal.json<br>TC-048010 → TD-TC-048010.step1.purchase.json, TD-TC-048010.step2.timeout-reversal.json<br>TC-048011 → TD-TC-048011.step1.purchase.json, TD-TC-048011.step2.timeout-reversal.json, TD-TC-048011.step3.timeout-reversal.json<br>TC-048012 → TD-TC-048012.step1.purchase.json, TD-TC-048012.step2.timeout-reversal.json<br>TC-048013 → TD-TC-048013.step1.purchase.json, TD-TC-048013.step2.timeout-reversal.json<br>TC-048014 → TD-TC-048014.step1.purchase.json, TD-TC-048014.step2.timeout-reversal.json<br>TC-048015 → TD-TC-048015.step1.purchase.json, TD-TC-048015.step2.timeout-reversal.json, TD-TC-048015.step3.timeout-reversal.json, TD-TC-048015.step4.timeout-reversal.json<br>TC-048016 → TD-TC-048016.step1.purchase.json, TD-TC-048016.step2.reversal.json, TD-TC-048016.step3.totals.json<br>TC-048034 → TD-TC-048034.step1.purchase.json, TD-TC-048034.step2.reversal.json<br>TC-048035 → TD-TC-048035.step1.purchase.json, TD-TC-048035.step2.reversal.json<br>TC-048036 → TD-TC-048036.step1.purchase.json, TD-TC-048036.step2.timeout-reversal.json<br>TC-048037 → TD-TC-048037.step1.purchase.json, TD-TC-048037.step2.timeout-reversal.json<br>TC-048041 → TD-TC-048041.step1.purchase.json, TD-TC-048041.step2.reversal.json<br>TC-048042 → TD-TC-048042.step1.purchase.json, TD-TC-048042.step2.timeout-reversal.json<br>TC-048043 → TD-TC-048043.step1.purchase.json, TD-TC-048043.step2.timeout-reversal.json, TD-TC-048043.step3.timeout-reversal.json<br>TC-048044 → TD-TC-048044.step1.purchase.json, TD-TC-048044.step2.timeout-reversal.json<br>TC-048045 → TD-TC-048045.step1.purchase.json, TD-TC-048045.step2.timeout-reversal.json<br>TC-048046 → TD-TC-048046.step1.purchase.json, TD-TC-048046.step2.timeout-reversal.json<br>TC-048047 → TD-TC-048047.step1.purchase.json, TD-TC-048047.step2.timeout-reversal.json, TD-TC-048047.step3.timeout-reversal.json, TD-TC-048047.step4.timeout-reversal.json<br>TC-048048 → TD-TC-048048.step1.purchase.json, TD-TC-048048.step2.reversal.json, TD-TC-048048.step3.totals.json<br>TC-048066 → TD-TC-048066.step1.purchase.json, TD-TC-048066.step2.reversal.json<br>TC-048067 → TD-TC-048067.step1.purchase.json, TD-TC-048067.step2.reversal.json<br>TC-048068 → TD-TC-048068.step1.purchase.json, TD-TC-048068.step2.timeout-reversal.json<br>TC-048069 → TD-TC-048069.step1.purchase.json, TD-TC-048069.step2.timeout-reversal.json<br>TC-048073 → TD-TC-048073.step1.purchase.json, TD-TC-048073.step2.reversal.json<br>TC-048074 → TD-TC-048074.step1.purchase.json, TD-TC-048074.step2.timeout-reversal.json<br>TC-048075 → TD-TC-048075.step1.purchase.json, TD-TC-048075.step2.timeout-reversal.json, TD-TC-048075.step3.timeout-reversal.json<br>TC-048076 → TD-TC-048076.step1.purchase.json, TD-TC-048076.step2.timeout-reversal.json<br>TC-048077 → TD-TC-048077.step1.purchase.json, TD-TC-048077.step2.timeout-reversal.json<br>TC-048078 → TD-TC-048078.step1.purchase.json, TD-TC-048078.step2.timeout-reversal.json<br>TC-048079 → TD-TC-048079.step1.purchase.json, TD-TC-048079.step2.timeout-reversal.json, TD-TC-048079.step3.timeout-reversal.json, TD-TC-048079.step4.timeout-reversal.json<br>TC-048080 → TD-TC-048080.step1.purchase.json, TD-TC-048080.step2.reversal.json, TD-TC-048080.step3.totals.json<br>TC-048098 → TD-TC-048098.step1.purchase.json, TD-TC-048098.step2.reversal.json<br>TC-048099 → TD-TC-048099.step1.purchase.json, TD-TC-048099.step2.reversal.json<br>TC-048100 → TD-TC-048100.step1.purchase.json, TD-TC-048100.step2.timeout-reversal.json<br>TC-048101 → TD-TC-048101.step1.purchase.json, TD-TC-048101.step2.timeout-reversal.json<br>TC-048104 → TD-TC-048104.step1.purchase.json, TD-TC-048104.step2.reversal.json<br>TC-048105 → TD-TC-048105.step1.purchase.json, TD-TC-048105.step2.timeout-reversal.json<br>TC-048106 → TD-TC-048106.step1.purchase.json, TD-TC-048106.step2.timeout-reversal.json, TD-TC-048106.step3.timeout-reversal.json<br>TC-048107 → TD-TC-048107.step1.purchase.json, TD-TC-048107.step2.timeout-reversal.json<br>TC-048108 → TD-TC-048108.step1.purchase.json, TD-TC-048108.step2.timeout-reversal.json<br>TC-048109 → TD-TC-048109.step1.purchase.json, TD-TC-048109.step2.timeout-reversal.json<br>TC-048110 → TD-TC-048110.step1.purchase.json, TD-TC-048110.step2.timeout-reversal.json, TD-TC-048110.step3.timeout-reversal.json, TD-TC-048110.step4.timeout-reversal.json<br>TC-048111 → TD-TC-048111.step1.purchase.json, TD-TC-048111.step2.reversal.json, TD-TC-048111.step3.totals.json<br>TC-048130 → TD-TC-048130.step1.purchase.json, TD-TC-048130.step2.reversal.json<br>TC-048131 → TD-TC-048131.step1.purchase.json, TD-TC-048131.step2.reversal.json<br>TC-048132 → TD-TC-048132.step1.purchase.json, TD-TC-048132.step2.timeout-reversal.json<br>TC-048133 → TD-TC-048133.step1.purchase.json, TD-TC-048133.step2.timeout-reversal.json<br>TC-048137 → TD-TC-048137.step1.purchase.json, TD-TC-048137.step2.reversal.json<br>TC-048138 → TD-TC-048138.step1.purchase.json, TD-TC-048138.step2.timeout-reversal.json<br>TC-048139 → TD-TC-048139.step1.purchase.json, TD-TC-048139.step2.timeout-reversal.json, TD-TC-048139.step3.timeout-reversal.json<br>TC-048140 → TD-TC-048140.step1.purchase.json, TD-TC-048140.step2.timeout-reversal.json<br>TC-048141 → TD-TC-048141.step1.purchase.json, TD-TC-048141.step2.timeout-reversal.json<br>TC-048142 → TD-TC-048142.step1.purchase.json, TD-TC-048142.step2.timeout-reversal.json<br>TC-048143 → TD-TC-048143.step1.purchase.json, TD-TC-048143.step2.timeout-reversal.json, TD-TC-048143.step3.timeout-reversal.json, TD-TC-048143.step4.timeout-reversal.json<br>TC-048144 → TD-TC-048144.step1.purchase.json, TD-TC-048144.step2.reversal.json, TD-TC-048144.step3.totals.json<br>TC-048152 → TD-TC-048152.step1.auth-only.json, TD-TC-048152.step2.cancellation.json<br>TC-048153 → TD-TC-048153.step1.auth-only.json, TD-TC-048153.step2.cancellation.json<br>TC-048156 → TD-TC-048156.step1.auth-only.json, TD-TC-048156.step2.cancellation.json<br>TC-048158 → TD-TC-048158.step1.auth-only.json, TD-TC-048158.step2.completion.json, TD-TC-048158.step3.reversal.json<br>TC-048159 → TD-TC-048159.step1.auth-only.json, TD-TC-048159.step2.completion.json, TD-TC-048159.step3.timeout-reversal.json<br>TC-048164 → TD-TC-048164.step1.auth-only.json, TD-TC-048164.step2.cancellation.json, TD-TC-048164.step3.cancellation.json<br>TC-048165 → TD-TC-048165.step1.auth-only.json, TD-TC-048165.step2.cancellation.json, TD-TC-048165.step3.totals.json<br>TC-048172 → TD-TC-048172.step1.auth-only.json, TD-TC-048172.step2.cancellation.json<br>TC-048173 → TD-TC-048173.step1.auth-only.json, TD-TC-048173.step2.cancellation.json<br>TC-048176 → TD-TC-048176.step1.auth-only.json, TD-TC-048176.step2.cancellation.json<br>TC-048178 → TD-TC-048178.step1.auth-only.json, TD-TC-048178.step2.completion.json, TD-TC-048178.step3.reversal.json<br>TC-048179 → TD-TC-048179.step1.auth-only.json, TD-TC-048179.step2.completion.json, TD-TC-048179.step3.timeout-reversal.json<br>TC-048184 → TD-TC-048184.step1.auth-only.json, TD-TC-048184.step2.cancellation.json, TD-TC-048184.step3.cancellation.json<br>TC-048185 → TD-TC-048185.step1.auth-only.json, TD-TC-048185.step2.cancellation.json, TD-TC-048185.step3.totals.json<br>TC-048191 → TD-TC-048191.step1.auth-only.json, TD-TC-048191.step2.cancellation.json<br>TC-048194 → TD-TC-048194.step1.auth-only.json, TD-TC-048194.step2.cancellation.json<br>TC-048195 → TD-TC-048195.step1.auth-only.json, TD-TC-048195.step2.cancellation.json<br>TC-048198 → TD-TC-048198.step1.auth-only.json, TD-TC-048198.step2.cancellation.json<br>TC-048200 → TD-TC-048200.step1.auth-only.json, TD-TC-048200.step2.completion.json, TD-TC-048200.step3.reversal.json<br>TC-048201 → TD-TC-048201.step1.auth-only.json, TD-TC-048201.step2.completion.json, TD-TC-048201.step3.timeout-reversal.json<br>TC-048204 → TD-TC-048204.step1.auth-only.json, TD-TC-048204.step2.cancellation.json, TD-TC-048204.step3.cancellation.json<br>TC-048205 → TD-TC-048205.step1.auth-only.json, TD-TC-048205.step2.cancellation.json, TD-TC-048205.step3.totals.json<br>TC-048211 → TD-TC-048211.step1.auth-only.json, TD-TC-048211.step2.cancellation.json<br>TC-048212 → TD-TC-048212.step1.auth-only.json, TD-TC-048212.step2.cancellation.json<br>TC-048215 → TD-TC-048215.step1.auth-only.json, TD-TC-048215.step2.cancellation.json<br>TC-048217 → TD-TC-048217.step1.auth-only.json, TD-TC-048217.step2.completion.json, TD-TC-048217.step3.reversal.json<br>TC-048218 → TD-TC-048218.step1.auth-only.json, TD-TC-048218.step2.completion.json, TD-TC-048218.step3.timeout-reversal.json<br>TC-048221 → TD-TC-048221.step1.auth-only.json, TD-TC-048221.step2.cancellation.json, TD-TC-048221.step3.cancellation.json<br>TC-048222 → TD-TC-048222.step1.auth-only.json, TD-TC-048222.step2.cancellation.json, TD-TC-048222.step3.totals.json<br>TC-048228 → TD-TC-048228.step1.auth-only.json, TD-TC-048228.step2.cancellation.json<br>TC-048229 → TD-TC-048229.step1.auth-only.json, TD-TC-048229.step2.cancellation.json<br>TC-048232 → TD-TC-048232.step1.auth-only.json, TD-TC-048232.step2.cancellation.json<br>TC-048234 → TD-TC-048234.step1.auth-only.json, TD-TC-048234.step2.completion.json, TD-TC-048234.step3.reversal.json<br>TC-048235 → TD-TC-048235.step1.auth-only.json, TD-TC-048235.step2.completion.json, TD-TC-048235.step3.timeout-reversal.json<br>TC-048238 → TD-TC-048238.step1.auth-only.json, TD-TC-048238.step2.cancellation.json, TD-TC-048238.step3.cancellation.json<br>TC-048239 → TD-TC-048239.step1.auth-only.json, TD-TC-048239.step2.cancellation.json, TD-TC-048239.step3.totals.json<br>TC-048245 → TD-TC-048245.step1.auth-only.json, TD-TC-048245.step2.cancellation.json<br>TC-048246 → TD-TC-048246.step1.auth-only.json, TD-TC-048246.step2.cancellation.json<br>TC-048249 → TD-TC-048249.step1.auth-only.json, TD-TC-048249.step2.cancellation.json<br>TC-048251 → TD-TC-048251.step1.auth-only.json, TD-TC-048251.step2.completion.json, TD-TC-048251.step3.reversal.json<br>TC-048252 → TD-TC-048252.step1.auth-only.json, TD-TC-048252.step2.completion.json, TD-TC-048252.step3.timeout-reversal.json<br>TC-048255 → TD-TC-048255.step1.auth-only.json, TD-TC-048255.step2.cancellation.json, TD-TC-048255.step3.cancellation.json<br>TC-048256 → TD-TC-048256.step1.auth-only.json, TD-TC-048256.step2.cancellation.json, TD-TC-048256.step3.totals.json<br>TC-048262 → TD-TC-048262.step1.auth-only.json, TD-TC-048262.step2.cancellation.json<br>TC-048263 → TD-TC-048263.step1.auth-only.json, TD-TC-048263.step2.cancellation.json<br>TC-048266 → TD-TC-048266.step1.auth-only.json, TD-TC-048266.step2.cancellation.json<br>TC-048268 → TD-TC-048268.step1.auth-only.json, TD-TC-048268.step2.completion.json, TD-TC-048268.step3.reversal.json<br>TC-048269 → TD-TC-048269.step1.auth-only.json, TD-TC-048269.step2.completion.json, TD-TC-048269.step3.timeout-reversal.json<br>TC-048272 → TD-TC-048272.step1.auth-only.json, TD-TC-048272.step2.cancellation.json, TD-TC-048272.step3.cancellation.json<br>TC-048273 → TD-TC-048273.step1.auth-only.json, TD-TC-048273.step2.cancellation.json, TD-TC-048273.step3.totals.json<br>TC-048279 → TD-TC-048279.step1.auth-only.json, TD-TC-048279.step2.cancellation.json<br>TC-048280 → TD-TC-048280.step1.auth-only.json, TD-TC-048280.step2.cancellation.json<br>TC-048283 → TD-TC-048283.step1.auth-only.json, TD-TC-048283.step2.cancellation.json<br>TC-048285 → TD-TC-048285.step1.auth-only.json, TD-TC-048285.step2.completion.json, TD-TC-048285.step3.reversal.json<br>TC-048286 → TD-TC-048286.step1.auth-only.json, TD-TC-048286.step2.completion.json, TD-TC-048286.step3.timeout-reversal.json<br>TC-048289 → TD-TC-048289.step1.auth-only.json, TD-TC-048289.step2.cancellation.json, TD-TC-048289.step3.cancellation.json<br>TC-048290 → TD-TC-048290.step1.auth-only.json, TD-TC-048290.step2.cancellation.json, TD-TC-048290.step3.totals.json<br>TC-048310 → TD-TC-048310.step1.purchase.json, TD-TC-048310.step2.reversal.json, TD-TC-048310.step3.reversal.json<br>TC-048313 → TD-TC-048313.step1.purchase.json, TD-TC-048313.step2.reversal.json, TD-TC-048313.step3.reversal.json<br>TC-048316 → TD-TC-048316.step1.purchase.json, TD-TC-048316.step2.reversal.json, TD-TC-048316.step3.reversal.json<br>TC-048318 → TD-TC-048318.step1.purchase.json, TD-TC-048318.step2.reversal.json, TD-TC-048318.step3.reversal.json<br>TC-048320 → TD-TC-048320.step1.purchase.json, TD-TC-048320.step2.reversal.json, TD-TC-048320.step3.reversal.json<br>TC-048322 → TD-TC-048322.step1.purchase.json, TD-TC-048322.step2.reversal.json, TD-TC-048322.step3.reversal.json<br>TC-048324 → TD-TC-048324.step1.purchase.json, TD-TC-048324.step2.reversal.json, TD-TC-048324.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 2807 (expiry as YYMM on the follow-on)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047892** (BR88_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047892.step1.purchase.json`, `TD-TC-047892.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047892.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5563386067836578`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478921`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047892.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5563386067836578`**<br>• **Card Discretionary Block Data** = **`0728`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`K3V0JN`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0728' (July 2028). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2807'; the file repeats '0728', which read as YYMM is month '28' - not a valid month. ❌<br>• **Actual** = `0728` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2807` - the expiry as YYMM (the original's MMYY `0728` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 2807 (expiry as YYMM on the follow-on)<br><br>**Check by hand:** step 2, [TD-TC-047892.step2.reversal.json line 15](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-047892.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**27 TCs** (Main)<br>TC-047914 → TD-TC-047914.json<br>TC-047949 → TD-TC-047949.json<br>TC-047982 → TD-TC-047982.json<br>TC-047987 → TD-TC-047987.json<br>TC-047988 → TD-TC-047988.json<br>TC-047989 → TD-TC-047989.json<br>TC-048021 → TD-TC-048021.json<br>TC-048053 → TD-TC-048053.json<br>TC-048085 → TD-TC-048085.json<br>TC-048116 → TD-TC-048116.json<br>TC-048149 → TD-TC-048149.json<br>TC-048170 → TD-TC-048170.json<br>TC-048190 → TD-TC-048190.json<br>TC-048209 → TD-TC-048209.json<br>TC-048226 → TD-TC-048226.json<br>TC-048243 → TD-TC-048243.json<br>TC-048260 → TD-TC-048260.json<br>TC-048277 → TD-TC-048277.json<br>TC-048294 → TD-TC-048294.json<br>TC-048326 → TD-TC-048326.json<br>TC-048328 → TD-TC-048328.json<br>TC-048330 → TD-TC-048330.json<br>TC-048332 → TD-TC-048332.json<br>TC-048334 → TD-TC-048334.json<br>TC-048336 → TD-TC-048336.json<br>TC-048338 → TD-TC-048338.json<br>TC-048351 → TD-TC-048351.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 0020 (Credit / Signature Debit original)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047914** (BR88_TS1_TC37)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-047914.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5198887297166093`**<br>• **Card Discretionary Block Data** = **`300720172577244`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`479141`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** 0020 (Credit / Signature Debit original)<br><br>**Check by hand:** step 1, [TD-TC-047914.json line 10](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-047914.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-048166 → TD-TC-048166.step1.auth-only.json, TD-TC-048166.step2.completion.json, TD-TC-048166.step3.totals.json<br>TC-048167 → TD-TC-048167.step1.auth-only.json, TD-TC-048167.step2.totals.json<br>TC-048186 → TD-TC-048186.step1.auth-only.json, TD-TC-048186.step2.completion.json, TD-TC-048186.step3.totals.json<br>TC-048187 → TD-TC-048187.step1.auth-only.json, TD-TC-048187.step2.totals.json<br>TC-048206 → TD-TC-048206.step1.auth-only.json, TD-TC-048206.step2.completion.json, TD-TC-048206.step3.totals.json<br>TC-048207 → TD-TC-048207.step1.auth-only.json, TD-TC-048207.step2.totals.json<br>TC-048223 → TD-TC-048223.step1.auth-only.json, TD-TC-048223.step2.completion.json, TD-TC-048223.step3.totals.json<br>TC-048224 → TD-TC-048224.step1.auth-only.json, TD-TC-048224.step2.totals.json<br>TC-048240 → TD-TC-048240.step1.auth-only.json, TD-TC-048240.step2.completion.json, TD-TC-048240.step3.totals.json<br>TC-048241 → TD-TC-048241.step1.auth-only.json, TD-TC-048241.step2.totals.json<br>TC-048257 → TD-TC-048257.step1.auth-only.json, TD-TC-048257.step2.completion.json, TD-TC-048257.step3.totals.json<br>TC-048258 → TD-TC-048258.step1.auth-only.json, TD-TC-048258.step2.totals.json<br>TC-048274 → TD-TC-048274.step1.auth-only.json, TD-TC-048274.step2.completion.json, TD-TC-048274.step3.totals.json<br>TC-048275 → TD-TC-048275.step1.auth-only.json, TD-TC-048275.step2.totals.json<br>TC-048291 → TD-TC-048291.step1.auth-only.json, TD-TC-048291.step2.completion.json, TD-TC-048291.step3.totals.json<br>TC-048292 → TD-TC-048292.step1.auth-only.json, TD-TC-048292.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** CC count 00001; amount and grand total 00001500<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Reversal decreases the count and dollar amount of the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "A Merchandise Return increases the count and decreases the dollar amount for the corresponding category as well as the grand total." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.70** (printed 9-8), Section 9.2 Local Totals: "The grand total includes all transactions except the non-financial transactions grouped in the following categories: • AO—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=70>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.232** (printed 12-18): definition of Segment 105 12.6 Totals Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=232>)<br>
**CODE-RULE-052** (compendium p.292) [AI review]: "Local totals: Purchase +count/+amount" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-052** (compendium p.292): "Local totals: Purchase +count/+amount; Reversal −count/−amount; Merchandise Return +count/−amount; Account Verify +count only. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**CODE-RULE-053** (compendium p.292): "Grand total excludes AO, SV1, SV3, SV4, HD; non-gift card cancellations subtract from AO. p9-8" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=292>)<br>
**SEG-RULE-058** (compendium p.39): "Seg 105 card type with no data -> its category total is not sent (sent only when data occurs). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br>
**SEG-RULE-059** (compendium p.39): "Seg 105 category totals -> identified by Card Label (4), Count (5), Amount (8). (p12-20)" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=39>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048166** (BR88_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048166.step1.auth-only.json`, `TD-TC-048166.step2.completion.json`, `TD-TC-048166.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048166.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5560836345748741`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`481661`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-048166.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560836345748741`**<br>• **Card Discretionary Block Data** = **`0129`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`481661`**<br>• **Approval Number** = **`PWNDGP`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-048166.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`TIITLF3E`**<br>• **Software Version** = **`E629SIPS`**<br>• **Firmware Version** = **`IZM6Y1BJ`**<br>• **Sequence Number** = **`481662`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** CC count 00001; amount and grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-048166.step3.totals.json line 5](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-048166.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**178 TCs** (Main)<br>TC-047880 → TD-TC-047880.json<br>TC-047881 → TD-TC-047881.json<br>TC-047882 → TD-TC-047882.json<br>TC-047883 → TD-TC-047883.json<br>TC-047884 → TD-TC-047884.json<br>TC-047885 → TD-TC-047885.json<br>TC-047886 → TD-TC-047886.json<br>TC-047887 → TD-TC-047887.json<br>TC-047888 → TD-TC-047888.json<br>TC-047889 → TD-TC-047889.json<br>TC-047890 → TD-TC-047890.json<br>TC-047891 → TD-TC-047891.json<br>TC-047896 → TD-TC-047896.json<br>TC-047897 → TD-TC-047897.json<br>TC-047898 → TD-TC-047898.json<br>TC-047908 → TD-TC-047908.json<br>TC-047909 → TD-TC-047909.json<br>TC-047910 → TD-TC-047910.json<br>TC-047911 → TD-TC-047911.json<br>TC-047912 → TD-TC-047912.json<br>TC-047913 → TD-TC-047913.json<br>TC-047915 → TD-TC-047915.json<br>TC-047916 → TD-TC-047916.json<br>TC-047917 → TD-TC-047917.json<br>TC-047918 → TD-TC-047918.json<br>TC-047919 → TD-TC-047919.json<br>TC-047920 → TD-TC-047920.json<br>TC-047921 → TD-TC-047921.json<br>TC-047922 → TD-TC-047922.json<br>TC-047923 → TD-TC-047923.json<br>TC-047924 → TD-TC-047924.json<br>TC-047925 → TD-TC-047925.json<br>TC-047926 → TD-TC-047926.json<br>TC-047927 → TD-TC-047927.json<br>TC-047932 → TD-TC-047932.json<br>TC-047933 → TD-TC-047933.json<br>TC-047934 → TD-TC-047934.json<br>TC-047935 → TD-TC-047935.json<br>TC-047945 → TD-TC-047945.json<br>TC-047946 → TD-TC-047946.json<br>TC-047947 → TD-TC-047947.json<br>TC-047948 → TD-TC-047948.json<br>TC-047950 → TD-TC-047950.json<br>TC-047952 → TD-TC-047952.json<br>TC-047954 → TD-TC-047954.json<br>TC-047955 → TD-TC-047955.json<br>TC-047956 → TD-TC-047956.json<br>TC-047957 → TD-TC-047957.json<br>TC-047959 → TD-TC-047959.json<br>TC-047960 → TD-TC-047960.json<br>TC-047961 → TD-TC-047961.json<br>TC-047962 → TD-TC-047962.json<br>TC-047967 → TD-TC-047967.json<br>TC-047969 → TD-TC-047969.json<br>TC-047979 → TD-TC-047979.json<br>TC-047980 → TD-TC-047980.json<br>TC-047981 → TD-TC-047981.json<br>TC-047984 → TD-TC-047984.json<br>TC-047985 → TD-TC-047985.json<br>TC-047986 → TD-TC-047986.json<br>TC-047990 → TD-TC-047990.json<br>TC-047991 → TD-TC-047991.json<br>TC-047993 → TD-TC-047993.json<br>TC-047994 → TD-TC-047994.json<br>TC-047995 → TD-TC-047995.json<br>TC-047996 → TD-TC-047996.json<br>TC-047998 → TD-TC-047998.json<br>TC-047999 → TD-TC-047999.json<br>TC-048000 → TD-TC-048000.json<br>TC-048001 → TD-TC-048001.json<br>TC-048006 → TD-TC-048006.json<br>TC-048008 → TD-TC-048008.json<br>TC-048018 → TD-TC-048018.json<br>TC-048019 → TD-TC-048019.json<br>TC-048020 → TD-TC-048020.json<br>TC-048023 → TD-TC-048023.json<br>TC-048025 → TD-TC-048025.json<br>TC-048026 → TD-TC-048026.json<br>TC-048027 → TD-TC-048027.json<br>TC-048028 → TD-TC-048028.json<br>TC-048030 → TD-TC-048030.json<br>TC-048031 → TD-TC-048031.json<br>TC-048032 → TD-TC-048032.json<br>TC-048033 → TD-TC-048033.json<br>TC-048038 → TD-TC-048038.json<br>TC-048040 → TD-TC-048040.json<br>TC-048050 → TD-TC-048050.json<br>TC-048051 → TD-TC-048051.json<br>TC-048052 → TD-TC-048052.json<br>TC-048055 → TD-TC-048055.json<br>TC-048057 → TD-TC-048057.json<br>TC-048058 → TD-TC-048058.json<br>TC-048059 → TD-TC-048059.json<br>TC-048060 → TD-TC-048060.json<br>TC-048062 → TD-TC-048062.json<br>TC-048063 → TD-TC-048063.json<br>TC-048064 → TD-TC-048064.json<br>TC-048065 → TD-TC-048065.json<br>TC-048070 → TD-TC-048070.json<br>TC-048072 → TD-TC-048072.json<br>TC-048082 → TD-TC-048082.json<br>TC-048083 → TD-TC-048083.json<br>TC-048084 → TD-TC-048084.json<br>TC-048087 → TD-TC-048087.json<br>TC-048089 → TD-TC-048089.json<br>TC-048090 → TD-TC-048090.json<br>TC-048091 → TD-TC-048091.json<br>TC-048092 → TD-TC-048092.json<br>TC-048094 → TD-TC-048094.json<br>TC-048095 → TD-TC-048095.json<br>TC-048096 → TD-TC-048096.json<br>TC-048097 → TD-TC-048097.json<br>TC-048102 → TD-TC-048102.json<br>TC-048103 → TD-TC-048103.json<br>TC-048113 → TD-TC-048113.json<br>TC-048114 → TD-TC-048114.json<br>TC-048118 → TD-TC-048118.json<br>TC-048119 → TD-TC-048119.json<br>TC-048121 → TD-TC-048121.json<br>TC-048122 → TD-TC-048122.json<br>TC-048123 → TD-TC-048123.json<br>TC-048124 → TD-TC-048124.json<br>TC-048126 → TD-TC-048126.json<br>TC-048127 → TD-TC-048127.json<br>TC-048128 → TD-TC-048128.json<br>TC-048129 → TD-TC-048129.json<br>TC-048134 → TD-TC-048134.json<br>TC-048136 → TD-TC-048136.json<br>TC-048146 → TD-TC-048146.json<br>TC-048147 → TD-TC-048147.json<br>TC-048148 → TD-TC-048148.json<br>TC-048151 → TD-TC-048151.json<br>TC-048168 → TD-TC-048168.json<br>TC-048171 → TD-TC-048171.json<br>TC-048188 → TD-TC-048188.json<br>TC-048193 → TD-TC-048193.json<br>TC-048210 → TD-TC-048210.json<br>TC-048227 → TD-TC-048227.json<br>TC-048244 → TD-TC-048244.json<br>TC-048261 → TD-TC-048261.json<br>TC-048278 → TD-TC-048278.json<br>TC-048295 → TD-TC-048295.json<br>TC-048296 → TD-TC-048296.json<br>TC-048297 → TD-TC-048297.json<br>TC-048298 → TD-TC-048298.json<br>TC-048299 → TD-TC-048299.json<br>TC-048300 → TD-TC-048300.json<br>TC-048301 → TD-TC-048301.json<br>TC-048302 → TD-TC-048302.json<br>TC-048303 → TD-TC-048303.json<br>TC-048304 → TD-TC-048304.json<br>TC-048305 → TD-TC-048305.json<br>TC-048306 → TD-TC-048306.json<br>TC-048307 → TD-TC-048307.json<br>TC-048308 → TD-TC-048308.json<br>TC-048309 → TD-TC-048309.json<br>TC-048311 → TD-TC-048311.json<br>TC-048312 → TD-TC-048312.json<br>TC-048314 → TD-TC-048314.json<br>TC-048315 → TD-TC-048315.json<br>TC-048317 → TD-TC-048317.json<br>TC-048319 → TD-TC-048319.json<br>TC-048321 → TD-TC-048321.json<br>TC-048323 → TD-TC-048323.json<br>TC-048325 → TD-TC-048325.json<br>TC-048327 → TD-TC-048327.json<br>TC-048329 → TD-TC-048329.json<br>TC-048331 → TD-TC-048331.json<br>TC-048333 → TD-TC-048333.json<br>TC-048335 → TD-TC-048335.json<br>TC-048337 → TD-TC-048337.json<br>TC-048339 → TD-TC-048339.json<br>TC-048340 → TD-TC-048340.json<br>TC-048341 → TD-TC-048341.json<br>TC-048342 → TD-TC-048342.json<br>TC-048343 → TD-TC-048343.json<br>TC-048344 → TD-TC-048344.json<br>TC-048345 → TD-TC-048345.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>'0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 0020 (Credit / Signature Debit original)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047880** (BR88_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047880.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ❌<br>• **Account Number** = **`5560834377879021`**<br>• **Card Discretionary Block Data** = **`29122013324091551812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478801`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**What is wrong.** '0001' has Card Type '001', not 020 (Credit). ❌<br>• **Actual** = `0001` ❌<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** 0020 (Credit / Signature Debit original)<br><br>**Check by hand:** step 1, [TD-TC-047880.json line 10](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-047880.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**14 TCs** (Main)<br>TC-048098 → TD-TC-048098.step1.purchase.json, TD-TC-048098.step2.reversal.json<br>TC-048099 → TD-TC-048099.step1.purchase.json, TD-TC-048099.step2.reversal.json<br>TC-048100 → TD-TC-048100.step1.purchase.json, TD-TC-048100.step2.timeout-reversal.json<br>TC-048101 → TD-TC-048101.step1.purchase.json, TD-TC-048101.step2.timeout-reversal.json<br>TC-048106 → TD-TC-048106.step1.purchase.json, TD-TC-048106.step2.timeout-reversal.json, TD-TC-048106.step3.timeout-reversal.json<br>TC-048107 → TD-TC-048107.step1.purchase.json, TD-TC-048107.step2.timeout-reversal.json<br>TC-048116 → TD-TC-048116.json<br>TC-048262 → TD-TC-048262.step1.auth-only.json, TD-TC-048262.step2.cancellation.json<br>TC-048263 → TD-TC-048263.step1.auth-only.json, TD-TC-048263.step2.cancellation.json<br>TC-048264 → TD-TC-048264.step1.auth-only.json, TD-TC-048264.step2.completion.json<br>TC-048265 → TD-TC-048265.step1.auth-only.json, TD-TC-048265.step2.completion.json<br>TC-048272 → TD-TC-048272.step1.auth-only.json, TD-TC-048272.step2.cancellation.json, TD-TC-048272.step3.cancellation.json<br>TC-048276 → TD-TC-048276.step1.auth-only.json, TD-TC-048276.step2.completion.json<br>TC-048277 → TD-TC-048277.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048098** (BR88_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-048098.step1.purchase.json`, `TD-TC-048098.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048098.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560896904605138`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`480981`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-048098.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5560896904605138`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`IW4EEO`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-048098.step1.purchase.json line 27](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-048098.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**147 TCs** (Main)<br>TC-047893 → TD-TC-047893.step1.purchase.json, TD-TC-047893.step2.reversal.json<br>TC-047894 → TD-TC-047894.step1.purchase.json, TD-TC-047894.step2.timeout-reversal.json<br>TC-047895 → TD-TC-047895.step1.purchase.json, TD-TC-047895.step2.timeout-reversal.json<br>TC-047899 → TD-TC-047899.step1.purchase.json, TD-TC-047899.step2.reversal.json<br>TC-047900 → TD-TC-047900.step1.purchase.json, TD-TC-047900.step2.timeout-reversal.json<br>TC-047901 → TD-TC-047901.step1.purchase.json, TD-TC-047901.step2.timeout-reversal.json, TD-TC-047901.step3.timeout-reversal.json<br>TC-047902 → TD-TC-047902.step1.purchase.json, TD-TC-047902.step2.timeout-reversal.json<br>TC-047903 → TD-TC-047903.step1.purchase.json, TD-TC-047903.step2.timeout-reversal.json<br>TC-047904 → TD-TC-047904.step1.purchase.json, TD-TC-047904.step2.timeout-reversal.json<br>TC-047905 → TD-TC-047905.step1.purchase.json, TD-TC-047905.step2.timeout-reversal.json, TD-TC-047905.step3.timeout-reversal.json, TD-TC-047905.step4.timeout-reversal.json<br>TC-047906 → TD-TC-047906.step1.purchase.json, TD-TC-047906.step2.reversal.json, TD-TC-047906.step3.totals.json<br>TC-047907 → TD-TC-047907.step1.purchase.json, TD-TC-047907.step2.totals.json<br>TC-047928 → TD-TC-047928.step1.purchase.json, TD-TC-047928.step2.reversal.json<br>TC-047929 → TD-TC-047929.step1.purchase.json, TD-TC-047929.step2.reversal.json<br>TC-047930 → TD-TC-047930.step1.purchase.json, TD-TC-047930.step2.timeout-reversal.json<br>TC-047931 → TD-TC-047931.step1.purchase.json, TD-TC-047931.step2.timeout-reversal.json<br>TC-047936 → TD-TC-047936.step1.purchase.json, TD-TC-047936.step2.reversal.json<br>TC-047937 → TD-TC-047937.step1.purchase.json, TD-TC-047937.step2.timeout-reversal.json<br>TC-047938 → TD-TC-047938.step1.purchase.json, TD-TC-047938.step2.timeout-reversal.json, TD-TC-047938.step3.timeout-reversal.json<br>TC-047939 → TD-TC-047939.step1.purchase.json, TD-TC-047939.step2.timeout-reversal.json<br>TC-047940 → TD-TC-047940.step1.purchase.json, TD-TC-047940.step2.timeout-reversal.json<br>TC-047941 → TD-TC-047941.step1.purchase.json, TD-TC-047941.step2.timeout-reversal.json<br>TC-047942 → TD-TC-047942.step1.purchase.json, TD-TC-047942.step2.timeout-reversal.json, TD-TC-047942.step3.timeout-reversal.json, TD-TC-047942.step4.timeout-reversal.json<br>TC-047943 → TD-TC-047943.step1.purchase.json, TD-TC-047943.step2.reversal.json, TD-TC-047943.step3.totals.json<br>TC-047944 → TD-TC-047944.step1.purchase.json, TD-TC-047944.step2.totals.json<br>TC-047951 → TD-TC-047951.step1.purchase.json, TD-TC-047951.step2.reversal.json<br>TC-047963 → TD-TC-047963.step1.purchase.json, TD-TC-047963.step2.reversal.json<br>TC-047964 → TD-TC-047964.step1.purchase.json, TD-TC-047964.step2.reversal.json<br>TC-047965 → TD-TC-047965.step1.purchase.json, TD-TC-047965.step2.timeout-reversal.json<br>TC-047966 → TD-TC-047966.step1.purchase.json, TD-TC-047966.step2.timeout-reversal.json<br>TC-047970 → TD-TC-047970.step1.purchase.json, TD-TC-047970.step2.reversal.json<br>TC-047971 → TD-TC-047971.step1.purchase.json, TD-TC-047971.step2.timeout-reversal.json<br>TC-047972 → TD-TC-047972.step1.purchase.json, TD-TC-047972.step2.timeout-reversal.json, TD-TC-047972.step3.timeout-reversal.json<br>TC-047973 → TD-TC-047973.step1.purchase.json, TD-TC-047973.step2.timeout-reversal.json<br>TC-047974 → TD-TC-047974.step1.purchase.json, TD-TC-047974.step2.timeout-reversal.json<br>TC-047975 → TD-TC-047975.step1.purchase.json, TD-TC-047975.step2.timeout-reversal.json<br>TC-047976 → TD-TC-047976.step1.purchase.json, TD-TC-047976.step2.timeout-reversal.json, TD-TC-047976.step3.timeout-reversal.json, TD-TC-047976.step4.timeout-reversal.json<br>TC-047977 → TD-TC-047977.step1.purchase.json, TD-TC-047977.step2.reversal.json, TD-TC-047977.step3.totals.json<br>TC-047978 → TD-TC-047978.step1.purchase.json, TD-TC-047978.step2.totals.json<br>TC-048002 → TD-TC-048002.step1.purchase.json, TD-TC-048002.step2.reversal.json<br>TC-048003 → TD-TC-048003.step1.purchase.json, TD-TC-048003.step2.reversal.json<br>TC-048004 → TD-TC-048004.step1.purchase.json, TD-TC-048004.step2.timeout-reversal.json<br>TC-048005 → TD-TC-048005.step1.purchase.json, TD-TC-048005.step2.timeout-reversal.json<br>TC-048009 → TD-TC-048009.step1.purchase.json, TD-TC-048009.step2.reversal.json<br>TC-048010 → TD-TC-048010.step1.purchase.json, TD-TC-048010.step2.timeout-reversal.json<br>TC-048011 → TD-TC-048011.step1.purchase.json, TD-TC-048011.step2.timeout-reversal.json, TD-TC-048011.step3.timeout-reversal.json<br>TC-048012 → TD-TC-048012.step1.purchase.json, TD-TC-048012.step2.timeout-reversal.json<br>TC-048013 → TD-TC-048013.step1.purchase.json, TD-TC-048013.step2.timeout-reversal.json<br>TC-048014 → TD-TC-048014.step1.purchase.json, TD-TC-048014.step2.timeout-reversal.json<br>TC-048015 → TD-TC-048015.step1.purchase.json, TD-TC-048015.step2.timeout-reversal.json, TD-TC-048015.step3.timeout-reversal.json, TD-TC-048015.step4.timeout-reversal.json<br>TC-048016 → TD-TC-048016.step1.purchase.json, TD-TC-048016.step2.reversal.json, TD-TC-048016.step3.totals.json<br>TC-048017 → TD-TC-048017.step1.purchase.json, TD-TC-048017.step2.totals.json<br>TC-048130 → TD-TC-048130.step1.purchase.json, TD-TC-048130.step2.reversal.json<br>TC-048131 → TD-TC-048131.step1.purchase.json, TD-TC-048131.step2.reversal.json<br>TC-048132 → TD-TC-048132.step1.purchase.json, TD-TC-048132.step2.timeout-reversal.json<br>TC-048133 → TD-TC-048133.step1.purchase.json, TD-TC-048133.step2.timeout-reversal.json<br>TC-048137 → TD-TC-048137.step1.purchase.json, TD-TC-048137.step2.reversal.json<br>TC-048138 → TD-TC-048138.step1.purchase.json, TD-TC-048138.step2.timeout-reversal.json<br>TC-048139 → TD-TC-048139.step1.purchase.json, TD-TC-048139.step2.timeout-reversal.json, TD-TC-048139.step3.timeout-reversal.json<br>TC-048140 → TD-TC-048140.step1.purchase.json, TD-TC-048140.step2.timeout-reversal.json<br>TC-048141 → TD-TC-048141.step1.purchase.json, TD-TC-048141.step2.timeout-reversal.json<br>TC-048142 → TD-TC-048142.step1.purchase.json, TD-TC-048142.step2.timeout-reversal.json<br>TC-048143 → TD-TC-048143.step1.purchase.json, TD-TC-048143.step2.timeout-reversal.json, TD-TC-048143.step3.timeout-reversal.json, TD-TC-048143.step4.timeout-reversal.json<br>TC-048144 → TD-TC-048144.step1.purchase.json, TD-TC-048144.step2.reversal.json, TD-TC-048144.step3.totals.json<br>TC-048145 → TD-TC-048145.step1.purchase.json, TD-TC-048145.step2.totals.json<br>TC-048152 → TD-TC-048152.step1.auth-only.json, TD-TC-048152.step2.cancellation.json<br>TC-048153 → TD-TC-048153.step1.auth-only.json, TD-TC-048153.step2.cancellation.json<br>TC-048154 → TD-TC-048154.step1.auth-only.json, TD-TC-048154.step2.completion.json<br>TC-048155 → TD-TC-048155.step1.auth-only.json, TD-TC-048155.step2.completion.json<br>TC-048156 → TD-TC-048156.step1.auth-only.json, TD-TC-048156.step2.cancellation.json<br>TC-048157 → TD-TC-048157.step1.auth-only.json, TD-TC-048157.step2.completion.json<br>TC-048158 → TD-TC-048158.step1.auth-only.json, TD-TC-048158.step2.completion.json, TD-TC-048158.step3.reversal.json<br>TC-048159 → TD-TC-048159.step1.auth-only.json, TD-TC-048159.step2.completion.json, TD-TC-048159.step3.timeout-reversal.json<br>TC-048160 → TD-TC-048160.step1.auth-only.json, TD-TC-048160.step2.completion.json<br>TC-048161 → TD-TC-048161.step1.auth-only.json, TD-TC-048161.step2.completion.json<br>TC-048162 → TD-TC-048162.step1.auth-only.json, TD-TC-048162.step2.completion.json<br>TC-048163 → TD-TC-048163.step1.auth-only.json, TD-TC-048163.step2.completion.json<br>TC-048164 → TD-TC-048164.step1.auth-only.json, TD-TC-048164.step2.cancellation.json, TD-TC-048164.step3.cancellation.json<br>TC-048165 → TD-TC-048165.step1.auth-only.json, TD-TC-048165.step2.cancellation.json, TD-TC-048165.step3.totals.json<br>TC-048166 → TD-TC-048166.step1.auth-only.json, TD-TC-048166.step2.completion.json, TD-TC-048166.step3.totals.json<br>TC-048167 → TD-TC-048167.step1.auth-only.json, TD-TC-048167.step2.totals.json<br>TC-048172 → TD-TC-048172.step1.auth-only.json, TD-TC-048172.step2.cancellation.json<br>TC-048173 → TD-TC-048173.step1.auth-only.json, TD-TC-048173.step2.cancellation.json<br>TC-048174 → TD-TC-048174.step1.auth-only.json, TD-TC-048174.step2.completion.json<br>TC-048175 → TD-TC-048175.step1.auth-only.json, TD-TC-048175.step2.completion.json<br>TC-048176 → TD-TC-048176.step1.auth-only.json, TD-TC-048176.step2.cancellation.json<br>TC-048177 → TD-TC-048177.step1.auth-only.json, TD-TC-048177.step2.completion.json<br>TC-048178 → TD-TC-048178.step1.auth-only.json, TD-TC-048178.step2.completion.json, TD-TC-048178.step3.reversal.json<br>TC-048179 → TD-TC-048179.step1.auth-only.json, TD-TC-048179.step2.completion.json, TD-TC-048179.step3.timeout-reversal.json<br>TC-048180 → TD-TC-048180.step1.auth-only.json, TD-TC-048180.step2.completion.json<br>TC-048181 → TD-TC-048181.step1.auth-only.json, TD-TC-048181.step2.completion.json<br>TC-048182 → TD-TC-048182.step1.auth-only.json, TD-TC-048182.step2.completion.json<br>TC-048183 → TD-TC-048183.step1.auth-only.json, TD-TC-048183.step2.completion.json<br>TC-048184 → TD-TC-048184.step1.auth-only.json, TD-TC-048184.step2.cancellation.json, TD-TC-048184.step3.cancellation.json<br>TC-048185 → TD-TC-048185.step1.auth-only.json, TD-TC-048185.step2.cancellation.json, TD-TC-048185.step3.totals.json<br>TC-048186 → TD-TC-048186.step1.auth-only.json, TD-TC-048186.step2.completion.json, TD-TC-048186.step3.totals.json<br>TC-048187 → TD-TC-048187.step1.auth-only.json, TD-TC-048187.step2.totals.json<br>TC-048191 → TD-TC-048191.step1.auth-only.json, TD-TC-048191.step2.cancellation.json<br>TC-048192 → TD-TC-048192.step1.auth-only.json, TD-TC-048192.step2.completion.json<br>TC-048194 → TD-TC-048194.step1.auth-only.json, TD-TC-048194.step2.cancellation.json<br>TC-048195 → TD-TC-048195.step1.auth-only.json, TD-TC-048195.step2.cancellation.json<br>TC-048196 → TD-TC-048196.step1.auth-only.json, TD-TC-048196.step2.completion.json<br>TC-048197 → TD-TC-048197.step1.auth-only.json, TD-TC-048197.step2.completion.json<br>TC-048198 → TD-TC-048198.step1.auth-only.json, TD-TC-048198.step2.cancellation.json<br>TC-048199 → TD-TC-048199.step1.auth-only.json, TD-TC-048199.step2.completion.json<br>TC-048200 → TD-TC-048200.step1.auth-only.json, TD-TC-048200.step2.completion.json, TD-TC-048200.step3.reversal.json<br>TC-048201 → TD-TC-048201.step1.auth-only.json, TD-TC-048201.step2.completion.json, TD-TC-048201.step3.timeout-reversal.json<br>TC-048202 → TD-TC-048202.step1.auth-only.json, TD-TC-048202.step2.completion.json<br>TC-048203 → TD-TC-048203.step1.auth-only.json, TD-TC-048203.step2.completion.json<br>TC-048204 → TD-TC-048204.step1.auth-only.json, TD-TC-048204.step2.cancellation.json, TD-TC-048204.step3.cancellation.json<br>TC-048205 → TD-TC-048205.step1.auth-only.json, TD-TC-048205.step2.cancellation.json, TD-TC-048205.step3.totals.json<br>TC-048206 → TD-TC-048206.step1.auth-only.json, TD-TC-048206.step2.completion.json, TD-TC-048206.step3.totals.json<br>TC-048207 → TD-TC-048207.step1.auth-only.json, TD-TC-048207.step2.totals.json<br>TC-048211 → TD-TC-048211.step1.auth-only.json, TD-TC-048211.step2.cancellation.json<br>TC-048212 → TD-TC-048212.step1.auth-only.json, TD-TC-048212.step2.cancellation.json<br>TC-048213 → TD-TC-048213.step1.auth-only.json, TD-TC-048213.step2.completion.json<br>TC-048214 → TD-TC-048214.step1.auth-only.json, TD-TC-048214.step2.completion.json<br>TC-048215 → TD-TC-048215.step1.auth-only.json, TD-TC-048215.step2.cancellation.json<br>TC-048216 → TD-TC-048216.step1.auth-only.json, TD-TC-048216.step2.completion.json<br>TC-048217 → TD-TC-048217.step1.auth-only.json, TD-TC-048217.step2.completion.json, TD-TC-048217.step3.reversal.json<br>TC-048218 → TD-TC-048218.step1.auth-only.json, TD-TC-048218.step2.completion.json, TD-TC-048218.step3.timeout-reversal.json<br>TC-048219 → TD-TC-048219.step1.auth-only.json, TD-TC-048219.step2.completion.json<br>TC-048220 → TD-TC-048220.step1.auth-only.json, TD-TC-048220.step2.completion.json<br>TC-048221 → TD-TC-048221.step1.auth-only.json, TD-TC-048221.step2.cancellation.json, TD-TC-048221.step3.cancellation.json<br>TC-048222 → TD-TC-048222.step1.auth-only.json, TD-TC-048222.step2.cancellation.json, TD-TC-048222.step3.totals.json<br>TC-048223 → TD-TC-048223.step1.auth-only.json, TD-TC-048223.step2.completion.json, TD-TC-048223.step3.totals.json<br>TC-048224 → TD-TC-048224.step1.auth-only.json, TD-TC-048224.step2.totals.json<br>TC-048279 → TD-TC-048279.step1.auth-only.json, TD-TC-048279.step2.cancellation.json<br>TC-048280 → TD-TC-048280.step1.auth-only.json, TD-TC-048280.step2.cancellation.json<br>TC-048281 → TD-TC-048281.step1.auth-only.json, TD-TC-048281.step2.completion.json<br>TC-048282 → TD-TC-048282.step1.auth-only.json, TD-TC-048282.step2.completion.json<br>TC-048283 → TD-TC-048283.step1.auth-only.json, TD-TC-048283.step2.cancellation.json<br>TC-048284 → TD-TC-048284.step1.auth-only.json, TD-TC-048284.step2.completion.json<br>TC-048285 → TD-TC-048285.step1.auth-only.json, TD-TC-048285.step2.completion.json, TD-TC-048285.step3.reversal.json<br>TC-048286 → TD-TC-048286.step1.auth-only.json, TD-TC-048286.step2.completion.json, TD-TC-048286.step3.timeout-reversal.json<br>TC-048287 → TD-TC-048287.step1.auth-only.json, TD-TC-048287.step2.completion.json<br>TC-048288 → TD-TC-048288.step1.auth-only.json, TD-TC-048288.step2.completion.json<br>TC-048289 → TD-TC-048289.step1.auth-only.json, TD-TC-048289.step2.cancellation.json, TD-TC-048289.step3.cancellation.json<br>TC-048290 → TD-TC-048290.step1.auth-only.json, TD-TC-048290.step2.cancellation.json, TD-TC-048290.step3.totals.json<br>TC-048291 → TD-TC-048291.step1.auth-only.json, TD-TC-048291.step2.completion.json, TD-TC-048291.step3.totals.json<br>TC-048292 → TD-TC-048292.step1.auth-only.json, TD-TC-048292.step2.totals.json<br>TC-048310 → TD-TC-048310.step1.purchase.json, TD-TC-048310.step2.reversal.json, TD-TC-048310.step3.reversal.json<br>TC-048313 → TD-TC-048313.step1.purchase.json, TD-TC-048313.step2.reversal.json, TD-TC-048313.step3.reversal.json<br>TC-048316 → TD-TC-048316.step1.purchase.json, TD-TC-048316.step2.reversal.json, TD-TC-048316.step3.reversal.json<br>TC-048318 → TD-TC-048318.step1.purchase.json, TD-TC-048318.step2.reversal.json, TD-TC-048318.step3.reversal.json<br>TC-048324 → TD-TC-048324.step1.purchase.json, TD-TC-048324.step2.reversal.json, TD-TC-048324.step3.reversal.json<br>TC-048348 → TD-TC-048348.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '1228' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047892.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047893** (BR88_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047893.step1.purchase.json`, `TD-TC-047893.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047893.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532809773609912`**<br>• **Card Discretionary Block Data** = **`1228`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478931`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047893.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5532809773609912`**<br>• **Card Discretionary Block Data** = **`1228`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478931`**<br>• **Approval Number** = **`1LNN1Y`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '1228' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `1228` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-047893.step1.purchase.json line 15](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-047893.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-048087 → TD-TC-048087.json<br>TC-048089 → TD-TC-048089.json<br>TC-048090 → TD-TC-048090.json<br>TC-048091 → TD-TC-048091.json<br>TC-048092 → TD-TC-048092.json<br>TC-048094 → TD-TC-048094.json<br>TC-048095 → TD-TC-048095.json<br>TC-048096 → TD-TC-048096.json<br>TC-048097 → TD-TC-048097.json<br>TC-048102 → TD-TC-048102.json<br>TC-048103 → TD-TC-048103.json<br>TC-048104 → TD-TC-048104.step1.purchase.json, TD-TC-048104.step2.reversal.json<br>TC-048105 → TD-TC-048105.step1.purchase.json, TD-TC-048105.step2.timeout-reversal.json<br>TC-048108 → TD-TC-048108.step1.purchase.json, TD-TC-048108.step2.timeout-reversal.json<br>TC-048109 → TD-TC-048109.step1.purchase.json, TD-TC-048109.step2.timeout-reversal.json<br>TC-048110 → TD-TC-048110.step1.purchase.json, TD-TC-048110.step2.timeout-reversal.json, TD-TC-048110.step3.timeout-reversal.json, TD-TC-048110.step4.timeout-reversal.json<br>TC-048111 → TD-TC-048111.step1.purchase.json, TD-TC-048111.step2.reversal.json, TD-TC-048111.step3.totals.json<br>TC-048112 → TD-TC-048112.step1.purchase.json, TD-TC-048112.step2.totals.json<br>TC-048113 → TD-TC-048113.json<br>TC-048114 → TD-TC-048114.json<br>TC-048118 → TD-TC-048118.json<br>TC-048261 → TD-TC-048261.json<br>TC-048266 → TD-TC-048266.step1.auth-only.json, TD-TC-048266.step2.cancellation.json<br>TC-048267 → TD-TC-048267.step1.auth-only.json, TD-TC-048267.step2.completion.json<br>TC-048268 → TD-TC-048268.step1.auth-only.json, TD-TC-048268.step2.completion.json, TD-TC-048268.step3.reversal.json<br>TC-048269 → TD-TC-048269.step1.auth-only.json, TD-TC-048269.step2.completion.json, TD-TC-048269.step3.timeout-reversal.json<br>TC-048270 → TD-TC-048270.step1.auth-only.json, TD-TC-048270.step2.completion.json<br>TC-048271 → TD-TC-048271.step1.auth-only.json, TD-TC-048271.step2.completion.json<br>TC-048273 → TD-TC-048273.step1.auth-only.json, TD-TC-048273.step2.cancellation.json, TD-TC-048273.step3.totals.json<br>TC-048274 → TD-TC-048274.step1.auth-only.json, TD-TC-048274.step2.completion.json, TD-TC-048274.step3.totals.json<br>TC-048275 → TD-TC-048275.step1.auth-only.json, TD-TC-048275.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**The Credential on File indicators are missing (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.568** (printed Appendix I-26), Appendix I. Variable Information Data Layouts - POS Additional Information (Table 032), Sub Table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=568>)<br>
**ATL105 2026-3, PDF p.583** (printed Appendix I-41), Appendix I. Variable Information Data Layouts - Merchant Supplementary Data (Table 049), Sub Table 02: "This field is required for all subsequent Credential on File transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=583>)<br>
**ATL105 2026-3, PDF p.142** (printed 10-65), Section 10.13.2.4.2 Stored Credential Use Cases: "Table ID 56 (Stored Credentials Transaction Additional Data), Sub Table ID 09 (MIT/CIT category and subcategory data) used to indicate category and subcategory data for Cardholder initiated transaction (CIT) and Merchant initiated transactions (MIT) for MasterCard card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=142>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "10 Credential on file" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048087** (BR88_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-048087.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561589295882411`**<br>• **Card Discretionary Block Data** = **`0529`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`480871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-048087.json line 58](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-048087.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-048167 → TD-TC-048167.step1.auth-only.json, TD-TC-048167.step2.totals.json<br>TC-048187 → TD-TC-048187.step1.auth-only.json, TD-TC-048187.step2.totals.json<br>TC-048207 → TD-TC-048207.step1.auth-only.json, TD-TC-048207.step2.totals.json<br>TC-048224 → TD-TC-048224.step1.auth-only.json, TD-TC-048224.step2.totals.json<br>TC-048241 → TD-TC-048241.step1.auth-only.json, TD-TC-048241.step2.totals.json<br>TC-048258 → TD-TC-048258.step1.auth-only.json, TD-TC-048258.step2.totals.json<br>TC-048275 → TD-TC-048275.step1.auth-only.json, TD-TC-048275.step2.totals.json<br>TC-048292 → TD-TC-048292.step1.auth-only.json, TD-TC-048292.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'AO  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048167** (BR88_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-048167.step1.auth-only.json`, `TD-TC-048167.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-048167.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5560911229478416`**<br>• **Card Discretionary Block Data** = **`1130`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`481671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-048167.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`0X11NCJC`**<br>• **Software Version** = **`21LD8IBY`**<br>• **Firmware Version** = **`GGOHB3ZX`**<br>• **Sequence Number** = **`481672`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-048167.step2.totals.json line 20](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_data/TD-TC-048167.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**106 TCs** (Main)<br>TC-047900 → TD-TC-047900.step1.purchase.json, TD-TC-047900.step2.timeout-reversal.json<br>TC-047901 → TD-TC-047901.step1.purchase.json, TD-TC-047901.step2.timeout-reversal.json, TD-TC-047901.step3.timeout-reversal.json<br>TC-047903 → TD-TC-047903.step1.purchase.json, TD-TC-047903.step2.timeout-reversal.json<br>TC-047904 → TD-TC-047904.step1.purchase.json, TD-TC-047904.step2.timeout-reversal.json<br>TC-047905 → TD-TC-047905.step1.purchase.json, TD-TC-047905.step2.timeout-reversal.json, TD-TC-047905.step3.timeout-reversal.json, TD-TC-047905.step4.timeout-reversal.json<br>TC-047906 → TD-TC-047906.step1.purchase.json, TD-TC-047906.step2.reversal.json, TD-TC-047906.step3.totals.json<br>TC-047936 → TD-TC-047936.step1.purchase.json, TD-TC-047936.step2.reversal.json<br>TC-047937 → TD-TC-047937.step1.purchase.json, TD-TC-047937.step2.timeout-reversal.json<br>TC-047938 → TD-TC-047938.step1.purchase.json, TD-TC-047938.step2.timeout-reversal.json, TD-TC-047938.step3.timeout-reversal.json<br>TC-047940 → TD-TC-047940.step1.purchase.json, TD-TC-047940.step2.timeout-reversal.json<br>TC-047941 → TD-TC-047941.step1.purchase.json, TD-TC-047941.step2.timeout-reversal.json<br>TC-047942 → TD-TC-047942.step1.purchase.json, TD-TC-047942.step2.timeout-reversal.json, TD-TC-047942.step3.timeout-reversal.json, TD-TC-047942.step4.timeout-reversal.json<br>TC-047943 → TD-TC-047943.step1.purchase.json, TD-TC-047943.step2.reversal.json, TD-TC-047943.step3.totals.json<br>TC-047951 → TD-TC-047951.step1.purchase.json, TD-TC-047951.step2.reversal.json<br>TC-047970 → TD-TC-047970.step1.purchase.json, TD-TC-047970.step2.reversal.json<br>TC-047971 → TD-TC-047971.step1.purchase.json, TD-TC-047971.step2.timeout-reversal.json<br>TC-047972 → TD-TC-047972.step1.purchase.json, TD-TC-047972.step2.timeout-reversal.json, TD-TC-047972.step3.timeout-reversal.json<br>TC-047974 → TD-TC-047974.step1.purchase.json, TD-TC-047974.step2.timeout-reversal.json<br>TC-047975 → TD-TC-047975.step1.purchase.json, TD-TC-047975.step2.timeout-reversal.json<br>TC-047976 → TD-TC-047976.step1.purchase.json, TD-TC-047976.step2.timeout-reversal.json, TD-TC-047976.step3.timeout-reversal.json, TD-TC-047976.step4.timeout-reversal.json<br>TC-047977 → TD-TC-047977.step1.purchase.json, TD-TC-047977.step2.reversal.json, TD-TC-047977.step3.totals.json<br>TC-047986 → TD-TC-047986.json<br>TC-047990 → TD-TC-047990.json<br>TC-048009 → TD-TC-048009.step1.purchase.json, TD-TC-048009.step2.reversal.json<br>TC-048010 → TD-TC-048010.step1.purchase.json, TD-TC-048010.step2.timeout-reversal.json<br>TC-048011 → TD-TC-048011.step1.purchase.json, TD-TC-048011.step2.timeout-reversal.json, TD-TC-048011.step3.timeout-reversal.json<br>TC-048013 → TD-TC-048013.step1.purchase.json, TD-TC-048013.step2.timeout-reversal.json<br>TC-048014 → TD-TC-048014.step1.purchase.json, TD-TC-048014.step2.timeout-reversal.json<br>TC-048015 → TD-TC-048015.step1.purchase.json, TD-TC-048015.step2.timeout-reversal.json, TD-TC-048015.step3.timeout-reversal.json, TD-TC-048015.step4.timeout-reversal.json<br>TC-048016 → TD-TC-048016.step1.purchase.json, TD-TC-048016.step2.reversal.json, TD-TC-048016.step3.totals.json<br>TC-048041 → TD-TC-048041.step1.purchase.json, TD-TC-048041.step2.reversal.json<br>TC-048042 → TD-TC-048042.step1.purchase.json, TD-TC-048042.step2.timeout-reversal.json<br>TC-048043 → TD-TC-048043.step1.purchase.json, TD-TC-048043.step2.timeout-reversal.json, TD-TC-048043.step3.timeout-reversal.json<br>TC-048045 → TD-TC-048045.step1.purchase.json, TD-TC-048045.step2.timeout-reversal.json<br>TC-048046 → TD-TC-048046.step1.purchase.json, TD-TC-048046.step2.timeout-reversal.json<br>TC-048047 → TD-TC-048047.step1.purchase.json, TD-TC-048047.step2.timeout-reversal.json, TD-TC-048047.step3.timeout-reversal.json, TD-TC-048047.step4.timeout-reversal.json<br>TC-048048 → TD-TC-048048.step1.purchase.json, TD-TC-048048.step2.reversal.json, TD-TC-048048.step3.totals.json<br>TC-048073 → TD-TC-048073.step1.purchase.json, TD-TC-048073.step2.reversal.json<br>TC-048074 → TD-TC-048074.step1.purchase.json, TD-TC-048074.step2.timeout-reversal.json<br>TC-048075 → TD-TC-048075.step1.purchase.json, TD-TC-048075.step2.timeout-reversal.json, TD-TC-048075.step3.timeout-reversal.json<br>TC-048077 → TD-TC-048077.step1.purchase.json, TD-TC-048077.step2.timeout-reversal.json<br>TC-048078 → TD-TC-048078.step1.purchase.json, TD-TC-048078.step2.timeout-reversal.json<br>TC-048079 → TD-TC-048079.step1.purchase.json, TD-TC-048079.step2.timeout-reversal.json, TD-TC-048079.step3.timeout-reversal.json, TD-TC-048079.step4.timeout-reversal.json<br>TC-048080 → TD-TC-048080.step1.purchase.json, TD-TC-048080.step2.reversal.json, TD-TC-048080.step3.totals.json<br>TC-048104 → TD-TC-048104.step1.purchase.json, TD-TC-048104.step2.reversal.json<br>TC-048105 → TD-TC-048105.step1.purchase.json, TD-TC-048105.step2.timeout-reversal.json<br>TC-048106 → TD-TC-048106.step1.purchase.json, TD-TC-048106.step2.timeout-reversal.json, TD-TC-048106.step3.timeout-reversal.json<br>TC-048108 → TD-TC-048108.step1.purchase.json, TD-TC-048108.step2.timeout-reversal.json<br>TC-048109 → TD-TC-048109.step1.purchase.json, TD-TC-048109.step2.timeout-reversal.json<br>TC-048110 → TD-TC-048110.step1.purchase.json, TD-TC-048110.step2.timeout-reversal.json, TD-TC-048110.step3.timeout-reversal.json, TD-TC-048110.step4.timeout-reversal.json<br>TC-048111 → TD-TC-048111.step1.purchase.json, TD-TC-048111.step2.reversal.json, TD-TC-048111.step3.totals.json<br>TC-048137 → TD-TC-048137.step1.purchase.json, TD-TC-048137.step2.reversal.json<br>TC-048138 → TD-TC-048138.step1.purchase.json, TD-TC-048138.step2.timeout-reversal.json<br>TC-048139 → TD-TC-048139.step1.purchase.json, TD-TC-048139.step2.timeout-reversal.json, TD-TC-048139.step3.timeout-reversal.json<br>TC-048141 → TD-TC-048141.step1.purchase.json, TD-TC-048141.step2.timeout-reversal.json<br>TC-048142 → TD-TC-048142.step1.purchase.json, TD-TC-048142.step2.timeout-reversal.json<br>TC-048143 → TD-TC-048143.step1.purchase.json, TD-TC-048143.step2.timeout-reversal.json, TD-TC-048143.step3.timeout-reversal.json, TD-TC-048143.step4.timeout-reversal.json<br>TC-048144 → TD-TC-048144.step1.purchase.json, TD-TC-048144.step2.reversal.json, TD-TC-048144.step3.totals.json<br>TC-048156 → TD-TC-048156.step1.auth-only.json, TD-TC-048156.step2.cancellation.json<br>TC-048158 → TD-TC-048158.step1.auth-only.json, TD-TC-048158.step2.completion.json, TD-TC-048158.step3.reversal.json<br>TC-048159 → TD-TC-048159.step1.auth-only.json, TD-TC-048159.step2.completion.json, TD-TC-048159.step3.timeout-reversal.json<br>TC-048164 → TD-TC-048164.step1.auth-only.json, TD-TC-048164.step2.cancellation.json, TD-TC-048164.step3.cancellation.json<br>TC-048165 → TD-TC-048165.step1.auth-only.json, TD-TC-048165.step2.cancellation.json, TD-TC-048165.step3.totals.json<br>TC-048176 → TD-TC-048176.step1.auth-only.json, TD-TC-048176.step2.cancellation.json<br>TC-048178 → TD-TC-048178.step1.auth-only.json, TD-TC-048178.step2.completion.json, TD-TC-048178.step3.reversal.json<br>TC-048179 → TD-TC-048179.step1.auth-only.json, TD-TC-048179.step2.completion.json, TD-TC-048179.step3.timeout-reversal.json<br>TC-048184 → TD-TC-048184.step1.auth-only.json, TD-TC-048184.step2.cancellation.json, TD-TC-048184.step3.cancellation.json<br>TC-048185 → TD-TC-048185.step1.auth-only.json, TD-TC-048185.step2.cancellation.json, TD-TC-048185.step3.totals.json<br>TC-048191 → TD-TC-048191.step1.auth-only.json, TD-TC-048191.step2.cancellation.json<br>TC-048198 → TD-TC-048198.step1.auth-only.json, TD-TC-048198.step2.cancellation.json<br>TC-048200 → TD-TC-048200.step1.auth-only.json, TD-TC-048200.step2.completion.json, TD-TC-048200.step3.reversal.json<br>TC-048201 → TD-TC-048201.step1.auth-only.json, TD-TC-048201.step2.completion.json, TD-TC-048201.step3.timeout-reversal.json<br>TC-048204 → TD-TC-048204.step1.auth-only.json, TD-TC-048204.step2.cancellation.json, TD-TC-048204.step3.cancellation.json<br>TC-048205 → TD-TC-048205.step1.auth-only.json, TD-TC-048205.step2.cancellation.json, TD-TC-048205.step3.totals.json<br>TC-048215 → TD-TC-048215.step1.auth-only.json, TD-TC-048215.step2.cancellation.json<br>TC-048217 → TD-TC-048217.step1.auth-only.json, TD-TC-048217.step2.completion.json, TD-TC-048217.step3.reversal.json<br>TC-048218 → TD-TC-048218.step1.auth-only.json, TD-TC-048218.step2.completion.json, TD-TC-048218.step3.timeout-reversal.json<br>TC-048221 → TD-TC-048221.step1.auth-only.json, TD-TC-048221.step2.cancellation.json, TD-TC-048221.step3.cancellation.json<br>TC-048222 → TD-TC-048222.step1.auth-only.json, TD-TC-048222.step2.cancellation.json, TD-TC-048222.step3.totals.json<br>TC-048232 → TD-TC-048232.step1.auth-only.json, TD-TC-048232.step2.cancellation.json<br>TC-048234 → TD-TC-048234.step1.auth-only.json, TD-TC-048234.step2.completion.json, TD-TC-048234.step3.reversal.json<br>TC-048235 → TD-TC-048235.step1.auth-only.json, TD-TC-048235.step2.completion.json, TD-TC-048235.step3.timeout-reversal.json<br>TC-048238 → TD-TC-048238.step1.auth-only.json, TD-TC-048238.step2.cancellation.json, TD-TC-048238.step3.cancellation.json<br>TC-048239 → TD-TC-048239.step1.auth-only.json, TD-TC-048239.step2.cancellation.json, TD-TC-048239.step3.totals.json<br>TC-048249 → TD-TC-048249.step1.auth-only.json, TD-TC-048249.step2.cancellation.json<br>TC-048251 → TD-TC-048251.step1.auth-only.json, TD-TC-048251.step2.completion.json, TD-TC-048251.step3.reversal.json<br>TC-048252 → TD-TC-048252.step1.auth-only.json, TD-TC-048252.step2.completion.json, TD-TC-048252.step3.timeout-reversal.json<br>TC-048255 → TD-TC-048255.step1.auth-only.json, TD-TC-048255.step2.cancellation.json, TD-TC-048255.step3.cancellation.json<br>TC-048256 → TD-TC-048256.step1.auth-only.json, TD-TC-048256.step2.cancellation.json, TD-TC-048256.step3.totals.json<br>TC-048266 → TD-TC-048266.step1.auth-only.json, TD-TC-048266.step2.cancellation.json<br>TC-048268 → TD-TC-048268.step1.auth-only.json, TD-TC-048268.step2.completion.json, TD-TC-048268.step3.reversal.json<br>TC-048269 → TD-TC-048269.step1.auth-only.json, TD-TC-048269.step2.completion.json, TD-TC-048269.step3.timeout-reversal.json<br>TC-048272 → TD-TC-048272.step1.auth-only.json, TD-TC-048272.step2.cancellation.json, TD-TC-048272.step3.cancellation.json<br>TC-048273 → TD-TC-048273.step1.auth-only.json, TD-TC-048273.step2.cancellation.json, TD-TC-048273.step3.totals.json<br>TC-048283 → TD-TC-048283.step1.auth-only.json, TD-TC-048283.step2.cancellation.json<br>TC-048285 → TD-TC-048285.step1.auth-only.json, TD-TC-048285.step2.completion.json, TD-TC-048285.step3.reversal.json<br>TC-048286 → TD-TC-048286.step1.auth-only.json, TD-TC-048286.step2.completion.json, TD-TC-048286.step3.timeout-reversal.json<br>TC-048289 → TD-TC-048289.step1.auth-only.json, TD-TC-048289.step2.cancellation.json, TD-TC-048289.step3.cancellation.json<br>TC-048290 → TD-TC-048290.step1.auth-only.json, TD-TC-048290.step2.cancellation.json, TD-TC-048290.step3.totals.json<br>TC-048310 → TD-TC-048310.step1.purchase.json, TD-TC-048310.step2.reversal.json, TD-TC-048310.step3.reversal.json<br>TC-048313 → TD-TC-048313.step1.purchase.json, TD-TC-048313.step2.reversal.json, TD-TC-048313.step3.reversal.json<br>TC-048316 → TD-TC-048316.step1.purchase.json, TD-TC-048316.step2.reversal.json, TD-TC-048316.step3.reversal.json<br>TC-048318 → TD-TC-048318.step1.purchase.json, TD-TC-048318.step2.reversal.json, TD-TC-048318.step3.reversal.json<br>TC-048320 → TD-TC-048320.step1.purchase.json, TD-TC-048320.step2.reversal.json, TD-TC-048320.step3.reversal.json<br>TC-048322 → TD-TC-048322.step1.purchase.json, TD-TC-048322.step2.reversal.json, TD-TC-048322.step3.reversal.json<br>TC-048324 → TD-TC-048324.step1.purchase.json, TD-TC-048324.step2.reversal.json, TD-TC-048324.step3.reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047899.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047900** (BR88_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-047900.step1.purchase.json`, `TD-TC-047900.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047900.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5567355535072468`**<br>• **Card Discretionary Block Data** = **`0328`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`479001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047900.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5567355535072468`**<br>• **Card Discretionary Block Data** = **`0328`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`479001`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_cases/test_cases.jsonl#L21>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**30 TCs** (Main)<br>TC-047881 → TD-TC-047881.json<br>TC-047887 → TD-TC-047887.json<br>TC-047888 → TD-TC-047888.json<br>TC-047896 → TD-TC-047896.json<br>TC-047917 → TD-TC-047917.json<br>TC-047923 → TD-TC-047923.json<br>TC-047924 → TD-TC-047924.json<br>TC-047932 → TD-TC-047932.json<br>TC-047952 → TD-TC-047952.json<br>TC-047959 → TD-TC-047959.json<br>TC-047967 → TD-TC-047967.json<br>TC-047991 → TD-TC-047991.json<br>TC-047998 → TD-TC-047998.json<br>TC-048006 → TD-TC-048006.json<br>TC-048023 → TD-TC-048023.json<br>TC-048030 → TD-TC-048030.json<br>TC-048038 → TD-TC-048038.json<br>TC-048055 → TD-TC-048055.json<br>TC-048062 → TD-TC-048062.json<br>TC-048070 → TD-TC-048070.json<br>TC-048087 → TD-TC-048087.json<br>TC-048094 → TD-TC-048094.json<br>TC-048102 → TD-TC-048102.json<br>TC-048119 → TD-TC-048119.json<br>TC-048126 → TD-TC-048126.json<br>TC-048134 → TD-TC-048134.json<br>TC-048346 → TD-TC-048346.json<br>TC-048347 → TD-TC-048347.json<br>TC-048348 → TD-TC-048348.json<br>TC-048350 → TD-TC-048350.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047881** (BR88_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-047881.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560834377879021`**<br>• **Card Discretionary Block Data** = **`29122013324091551812`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-048351 → TD-TC-048351.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048351** (BR88_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-048351.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560911220668080`**<br>• **Card Discretionary Block Data** = **`31032012082645427512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`483511`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 447](<../../../../30_11_11_full_run/star_signature_debit_signature_debit/test_cases/test_cases.jsonl#L447>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-047898`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Worklist main A2 (30-11): Opened TD-TC-047898.json, TD-TC-047935.json, TD-TC-047969.json and sidecars: each is a single original request whose Table 082 is declared awaiting_client_value, so uniqueness per terminal and retention across an IA series          cannot be shown (same as the 30-11 MasterCard decision).<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `9f48aff5`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047898** (BR88_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-047898.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `5291 (TC-047898), 3749 (TC-047935), 7411 (TC-047969); declared awaiting_client_value` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A2 (30-11): Opened TD-TC-047898.json, TD-TC-047935.json, TD-TC-047969.json and sidecars: each is a single original request whose Table 082 is declared awaiting_client_value, so uniqueness per terminal and retention across an IA series          cannot be shown (same as the 30-11 MasterCard decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-047935`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Same as TC-047898: Worklist main A2 (30-11): Opened TD-TC-047898.json, TD-TC-047935.json, TD-TC-047969.json and sidecars: each is a single original request whose Table 082 is declared awaiting_client_value, so uniqueness per terminal and retention across an IA series          cannot be shown (same as the 30-11 MasterCard decision).<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `332035f4`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047935** (BR88_TS2_TC20)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-047935.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-047898: Worklist main A2 (30-11): Opened TD-TC-047898.json, TD-TC-047935.json, TD-TC-047969.json and sidecars: each is a single original request whose Table 082 is declared awaiting_client_value, so uniqueness per terminal and retention across an IA series          cannot be shown (same as the 30-11 MasterCard decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-047969`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 111 → Table 082.**<br><br>Same as TC-047898: Worklist main A2 (30-11): Opened TD-TC-047898.json, TD-TC-047935.json, TD-TC-047969.json and sidecars: each is a single original request whose Table 082 is declared awaiting_client_value, so uniqueness per terminal and retention across an IA series          cannot be shown (same as the 30-11 MasterCard decision).<br><br>**Action:** Unique TTN per open original; same value on its subsequent transactions<br><br>**Recorded review:** `d2bc4309`; **NEEDS_SME**; confidence `medium`; rules read: VARINFO-RULE-196<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047969** (BR88_TS3_TC16)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved"*<br>**Goal:** Decision table: Purchase/Capture with incremental = original<br>**File:** `TD-TC-047969.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 111 → Table 082`<br><br>**Step 2: What the test data sends / setup.** `-` ⚠️<br><br>**Step 3: Conclusion.** Same as TC-047898: Worklist main A2 (30-11): Opened TD-TC-047898.json, TD-TC-047935.json, TD-TC-047969.json and sidecars: each is a single original request whose Table 082 is declared awaiting_client_value, so uniqueness per terminal and retention across an IA series          cannot be shown (same as the 30-11 MasterCard decision). ⚠️<br><br>**Step 4: Action.** Unique TTN per open original; same value on its subsequent transactions

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-048087`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; returned Appendix K table.**<br><br>Worklist main A4 (30-11): Opened TD-TC-048087.json (STAR Signature Debit Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `fe764cbf`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048087** (BR88_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-048087.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-048087.json (STAR Signature Debit Credential on File): Table 049 carries only sub-table 02, not sub-table 26. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-048087`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; returned Appendix K table.**<br><br>Worklist main A5 (30-11): Opened TD-TC-048087.json (STAR Signature Debit Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify.<br><br>**Action:** Check the returned table against its request gate<br><br>**Recorded review:** `dd66a3e5`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048087** (BR88_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-048087.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; returned Appendix K table`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only); no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-048087.json (STAR Signature Debit Credential on File): Table 049 carries only sub-table 02, not sub-table 27. The rule is about data returned in a response, which no request file can certify. ⚠️<br><br>**Step 4: Action.** Check the returned table against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-047892`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened TD-TC-047892.step1.purchase.json: a chip read (entry mode 05) sends only a 4-digit expiry. Per the 30-11 precedent, expiry-only card data on chip/stripe tests is left to the SME; the cited rules cover track parsing and keyed expiry, not this chip stand-in.<br><br>**Action:** Track 2 data after '=' or a keyed entry mode<br><br>**Recorded review:** `e116aba8`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010, ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047892** (BR88_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047892.step1.purchase.json`, `TD-TC-047892.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 1 Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0728; Table 005 = 051 (chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened TD-TC-047892.step1.purchase.json: a chip read (entry mode 05) sends only a 4-digit expiry. Per the 30-11 precedent, expiry-only card data on chip/stripe tests is left to the SME; the cited rules cover track parsing and keyed expiry, not this chip stand-in. ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-047893`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): Opened both legs: this is a real different-terminal reversal test, and step 2 uses a generated terminal. The recorded BA/dev decision treats it as an environment value, so the second terminal must come from BUYPASS - not a test data defect to confirm.<br><br>**Action:** A second terminal set up at BUYPASS<br><br>**Recorded review:** `b524ad09`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047893** (BR88_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047893.step1.purchase.json`, `TD-TC-047893.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened both legs: this is a real different-terminal reversal test, and step 2 uses a generated terminal. The recorded BA/dev decision treats it as an environment value, so the second terminal must come from BUYPASS - not a test data defect to confirm. ⚠️<br><br>**Step 4: Action.** A second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-047899`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C8 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code and no stated host setup; choosing one needs a verified oracle (30-11 precedent).<br><br>**Action:** One BUYPASS-confirmed reversal Response Code<br><br>**Recorded review:** `fa7aceaa`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047899** (BR88_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-047899.step1.purchase.json`, `TD-TC-047899.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `acceptable codes 0, 2 (tier INFER)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened the definition and both legs: the reversal step has no single asserted Response Code and no stated host setup; choosing one needs a verified oracle (30-11 precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed reversal Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-048087`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C9 (30-11): Opened TD-TC-048087.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout.<br><br>**Action:** BUYPASS-confirmed expiry format for stored credentials<br><br>**Recorded review:** `10ff9193`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048087** (BR88_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-048087.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0529; Table 005 = 101 (stored credential)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-048087.json: entry mode 10, not manual entry; no compendium rule in the worklist decides the COF expiry layout. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-048166`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): Opened the EMV authorization and the completion: the completion carries the Approval Number and no Segment 130; nothing in the worklist decides whether chip data is required.<br><br>**Action:** BUYPASS-confirmed chip-data requirement for the EMV completion<br><br>**Recorded review:** `9fb2c64a`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048166** (BR88_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048166.step1.auth-only.json`, `TD-TC-048166.step2.completion.json`, `TD-TC-048166.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 2 → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened the EMV authorization and the completion: the completion carries the Approval Number and no Segment 130; nothing in the worklist decides whether chip data is required. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed chip-data requirement for the EMV completion

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-048166`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): Opened the three legs: the totals send only a CC bucket after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains.<br><br>**Action:** Clarify AO bucket treatment after completion<br><br>**Recorded review:** `f52fccee`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-048166** (BR88_TS9_TC16)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-048166.step1.auth-only.json`, `TD-TC-048166.step2.completion.json`, `TD-TC-048166.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Step 3 Segment 105 → AO bucket`<br><br>**Step 2: What the test data sends / setup.** `Only CC bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): Opened the three legs: the totals send only a CC bucket after Authorization Only + completion; ATL105 excludes AO from the grand total but does not settle whether the AO bucket remains. ⚠️<br><br>**Step 4: Action.** Clarify AO bucket treatment after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-047988`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C5 (30-11): Opened TD-TC-047988.json and spec-find: the validator cites the credit card list (10.1.2), but ATL105 10.4.2 (PDF p.106) lists Signature Debit transactions without Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis.<br><br>**Conclusion:** Premise stated in ATL105<br><br>**Recorded review:** `b7c8c590`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/star_signature_debit_signature_debit/STAR_Signature_Debit_Signature_Debit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047988** (BR88_TS3_TC34)<br>**Name:** *"BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 STAR Signature Debit Signature Debit card (transaction not supported) → declined<br>**File:** `TD-TC-047988.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (C) on a STAR Signature Debit card → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-047988.json and spec-find: the validator cites the credit card list (10.1.2), but ATL105 10.4.2 (PDF p.106) lists Signature Debit transactions without Mail/Phone Reversal, so the 'not supported' premise has an ATL105 basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise stated in ATL105

</td>
</tr>
</tbody>
</table>
