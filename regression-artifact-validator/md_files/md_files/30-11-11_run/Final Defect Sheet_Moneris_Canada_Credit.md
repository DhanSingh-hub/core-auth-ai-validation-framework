# Run Set 30-11-2026: Defect Sheet (Moneris (Canada) Credit, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/moneris_canada_credit/test_cases/test_cases.jsonl>) (476 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/moneris_canada_credit/test_data>) (836 files)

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

**Main:** `atl105-full-generated-1d0704b14a`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `moneris_canada_credit:main:20261130-222440-d37fde` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 129 · FAIL 347

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Moneris_(Canada)_Credit_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md>) · easy-read: [Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md>)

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

1-6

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

7-9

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

10-17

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

18-20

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

§ Main: all 9 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-9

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (7 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

10-17

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

18-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 3 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `moneris_canada_credit@20261130-222440-d37fde`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**196 TCs** (Main)<br>TC-016817 → TD-TC-016817.step1.purchase.json, TD-TC-016817.step2.reversal.json<br>TC-016832 → TD-TC-016832.step1.purchase.json, TD-TC-016832.step2.reversal.json<br>TC-016833 → TD-TC-016833.step1.purchase.json, TD-TC-016833.step2.reversal.json<br>TC-016834 → TD-TC-016834.step1.purchase.json, TD-TC-016834.step2.timeout-reversal.json<br>TC-016835 → TD-TC-016835.step1.purchase.json, TD-TC-016835.step2.timeout-reversal.json<br>TC-016841 → TD-TC-016841.step1.purchase.json, TD-TC-016841.step2.reversal.json<br>TC-016842 → TD-TC-016842.step1.purchase.json, TD-TC-016842.step2.timeout-reversal.json<br>TC-016843 → TD-TC-016843.step1.purchase.json, TD-TC-016843.step2.void.json<br>TC-016845 → TD-TC-016845.step1.purchase.json, TD-TC-016845.step2.timeout-reversal.json, TD-TC-016845.step3.timeout-reversal.json<br>TC-016846 → TD-TC-016846.step1.purchase.json, TD-TC-016846.step2.timeout-reversal.json<br>TC-016847 → TD-TC-016847.step1.purchase.json, TD-TC-016847.step2.timeout-reversal.json<br>TC-016848 → TD-TC-016848.step1.purchase.json, TD-TC-016848.step2.timeout-reversal.json<br>TC-016849 → TD-TC-016849.step1.purchase.json, TD-TC-016849.step2.timeout-reversal.json<br>TC-016850 → TD-TC-016850.step1.purchase.json, TD-TC-016850.step2.timeout-reversal.json, TD-TC-016850.step3.timeout-reversal.json, TD-TC-016850.step4.timeout-reversal.json<br>TC-016851 → TD-TC-016851.step1.purchase.json, TD-TC-016851.step2.reversal.json, TD-TC-016851.step3.totals.json<br>TC-016873 → TD-TC-016873.step1.purchase.json, TD-TC-016873.step2.reversal.json<br>TC-016874 → TD-TC-016874.step1.purchase.json, TD-TC-016874.step2.reversal.json<br>TC-016875 → TD-TC-016875.step1.purchase.json, TD-TC-016875.step2.timeout-reversal.json<br>TC-016876 → TD-TC-016876.step1.purchase.json, TD-TC-016876.step2.timeout-reversal.json<br>TC-016881 → TD-TC-016881.step1.purchase.json, TD-TC-016881.step2.reversal.json<br>TC-016882 → TD-TC-016882.step1.purchase.json, TD-TC-016882.step2.timeout-reversal.json<br>TC-016883 → TD-TC-016883.step1.purchase.json, TD-TC-016883.step2.void.json<br>TC-016885 → TD-TC-016885.step1.purchase.json, TD-TC-016885.step2.timeout-reversal.json, TD-TC-016885.step3.timeout-reversal.json<br>TC-016886 → TD-TC-016886.step1.purchase.json, TD-TC-016886.step2.timeout-reversal.json<br>TC-016887 → TD-TC-016887.step1.purchase.json, TD-TC-016887.step2.timeout-reversal.json<br>TC-016888 → TD-TC-016888.step1.purchase.json, TD-TC-016888.step2.timeout-reversal.json<br>TC-016889 → TD-TC-016889.step1.purchase.json, TD-TC-016889.step2.timeout-reversal.json<br>TC-016890 → TD-TC-016890.step1.purchase.json, TD-TC-016890.step2.timeout-reversal.json, TD-TC-016890.step3.timeout-reversal.json, TD-TC-016890.step4.timeout-reversal.json<br>TC-016891 → TD-TC-016891.step1.purchase.json, TD-TC-016891.step2.reversal.json, TD-TC-016891.step3.totals.json<br>TC-016912 → TD-TC-016912.step1.purchase.json, TD-TC-016912.step2.reversal.json<br>TC-016913 → TD-TC-016913.step1.purchase.json, TD-TC-016913.step2.reversal.json<br>TC-016914 → TD-TC-016914.step1.purchase.json, TD-TC-016914.step2.timeout-reversal.json<br>TC-016915 → TD-TC-016915.step1.purchase.json, TD-TC-016915.step2.timeout-reversal.json<br>TC-016921 → TD-TC-016921.step1.purchase.json, TD-TC-016921.step2.reversal.json<br>TC-016922 → TD-TC-016922.step1.purchase.json, TD-TC-016922.step2.timeout-reversal.json<br>TC-016923 → TD-TC-016923.step1.purchase.json, TD-TC-016923.step2.void.json<br>TC-016925 → TD-TC-016925.step1.purchase.json, TD-TC-016925.step2.timeout-reversal.json, TD-TC-016925.step3.timeout-reversal.json<br>TC-016926 → TD-TC-016926.step1.purchase.json, TD-TC-016926.step2.timeout-reversal.json<br>TC-016927 → TD-TC-016927.step1.purchase.json, TD-TC-016927.step2.timeout-reversal.json<br>TC-016928 → TD-TC-016928.step1.purchase.json, TD-TC-016928.step2.timeout-reversal.json<br>TC-016929 → TD-TC-016929.step1.purchase.json, TD-TC-016929.step2.timeout-reversal.json<br>TC-016930 → TD-TC-016930.step1.purchase.json, TD-TC-016930.step2.timeout-reversal.json, TD-TC-016930.step3.timeout-reversal.json, TD-TC-016930.step4.timeout-reversal.json<br>TC-016931 → TD-TC-016931.step1.purchase.json, TD-TC-016931.step2.reversal.json, TD-TC-016931.step3.totals.json<br>TC-016952 → TD-TC-016952.step1.purchase.json, TD-TC-016952.step2.reversal.json<br>TC-016953 → TD-TC-016953.step1.purchase.json, TD-TC-016953.step2.reversal.json<br>TC-016954 → TD-TC-016954.step1.purchase.json, TD-TC-016954.step2.timeout-reversal.json<br>TC-016955 → TD-TC-016955.step1.purchase.json, TD-TC-016955.step2.timeout-reversal.json<br>TC-016960 → TD-TC-016960.step1.purchase.json, TD-TC-016960.step2.reversal.json<br>TC-016961 → TD-TC-016961.step1.purchase.json, TD-TC-016961.step2.timeout-reversal.json<br>TC-016962 → TD-TC-016962.step1.purchase.json, TD-TC-016962.step2.void.json<br>TC-016964 → TD-TC-016964.step1.purchase.json, TD-TC-016964.step2.timeout-reversal.json, TD-TC-016964.step3.timeout-reversal.json<br>TC-016965 → TD-TC-016965.step1.purchase.json, TD-TC-016965.step2.timeout-reversal.json<br>TC-016966 → TD-TC-016966.step1.purchase.json, TD-TC-016966.step2.timeout-reversal.json<br>TC-016967 → TD-TC-016967.step1.purchase.json, TD-TC-016967.step2.timeout-reversal.json<br>TC-016968 → TD-TC-016968.step1.purchase.json, TD-TC-016968.step2.timeout-reversal.json<br>TC-016969 → TD-TC-016969.step1.purchase.json, TD-TC-016969.step2.timeout-reversal.json, TD-TC-016969.step3.timeout-reversal.json, TD-TC-016969.step4.timeout-reversal.json<br>TC-016970 → TD-TC-016970.step1.purchase.json, TD-TC-016970.step2.reversal.json, TD-TC-016970.step3.totals.json<br>TC-016991 → TD-TC-016991.step1.purchase.json, TD-TC-016991.step2.reversal.json<br>TC-016992 → TD-TC-016992.step1.purchase.json, TD-TC-016992.step2.reversal.json<br>TC-016993 → TD-TC-016993.step1.purchase.json, TD-TC-016993.step2.timeout-reversal.json<br>TC-016994 → TD-TC-016994.step1.purchase.json, TD-TC-016994.step2.timeout-reversal.json<br>TC-016999 → TD-TC-016999.step1.purchase.json, TD-TC-016999.step2.reversal.json<br>TC-017000 → TD-TC-017000.step1.purchase.json, TD-TC-017000.step2.timeout-reversal.json<br>TC-017001 → TD-TC-017001.step1.purchase.json, TD-TC-017001.step2.void.json<br>TC-017003 → TD-TC-017003.step1.purchase.json, TD-TC-017003.step2.timeout-reversal.json, TD-TC-017003.step3.timeout-reversal.json<br>TC-017004 → TD-TC-017004.step1.purchase.json, TD-TC-017004.step2.timeout-reversal.json<br>TC-017005 → TD-TC-017005.step1.purchase.json, TD-TC-017005.step2.timeout-reversal.json<br>TC-017006 → TD-TC-017006.step1.purchase.json, TD-TC-017006.step2.timeout-reversal.json<br>TC-017007 → TD-TC-017007.step1.purchase.json, TD-TC-017007.step2.timeout-reversal.json<br>TC-017008 → TD-TC-017008.step1.purchase.json, TD-TC-017008.step2.timeout-reversal.json, TD-TC-017008.step3.timeout-reversal.json, TD-TC-017008.step4.timeout-reversal.json<br>TC-017009 → TD-TC-017009.step1.purchase.json, TD-TC-017009.step2.reversal.json, TD-TC-017009.step3.totals.json<br>TC-017016 → TD-TC-017016.step1.moto-purchase.json, TD-TC-017016.step2.moto-reversal.json<br>TC-017018 → TD-TC-017018.step1.moto-purchase.json, TD-TC-017018.step2.moto-reversal.json<br>TC-017019 → TD-TC-017019.step1.moto-purchase.json, TD-TC-017019.step2.moto-reversal.json<br>TC-017020 → TD-TC-017020.step1.moto-purchase.json, TD-TC-017020.step2.timeout-reversal.json<br>TC-017021 → TD-TC-017021.step1.moto-purchase.json, TD-TC-017021.step2.timeout-reversal.json<br>TC-017023 → TD-TC-017023.step1.moto-purchase.json, TD-TC-017023.step2.moto-reversal.json<br>TC-017024 → TD-TC-017024.step1.moto-purchase.json, TD-TC-017024.step2.timeout-reversal.json<br>TC-017025 → TD-TC-017025.step1.moto-purchase.json, TD-TC-017025.step2.moto-reversal.json, TD-TC-017025.step3.moto-reversal.json<br>TC-017026 → TD-TC-017026.step1.moto-purchase.json, TD-TC-017026.step2.timeout-reversal.json, TD-TC-017026.step3.timeout-reversal.json<br>TC-017027 → TD-TC-017027.step1.moto-purchase.json, TD-TC-017027.step2.timeout-reversal.json<br>TC-017028 → TD-TC-017028.step1.moto-purchase.json, TD-TC-017028.step2.moto-reversal.json, TD-TC-017028.step3.totals.json<br>TC-017032 → TD-TC-017032.step1.auth-only.json, TD-TC-017032.step2.cancellation.json<br>TC-017035 → TD-TC-017035.step1.auth-only.json, TD-TC-017035.step2.cancellation.json<br>TC-017036 → TD-TC-017036.step1.auth-only.json, TD-TC-017036.step2.cancellation.json<br>TC-017039 → TD-TC-017039.step1.auth-only.json, TD-TC-017039.step2.cancellation.json<br>TC-017041 → TD-TC-017041.step1.auth-only.json, TD-TC-017041.step2.completion.json, TD-TC-017041.step3.reversal.json<br>TC-017042 → TD-TC-017042.step1.auth-only.json, TD-TC-017042.step2.completion.json, TD-TC-017042.step3.timeout-reversal.json<br>TC-017045 → TD-TC-017045.step1.auth-only.json, TD-TC-017045.step2.cancellation.json<br>TC-017047 → TD-TC-017047.step1.auth-only.json, TD-TC-017047.step2.cancellation.json, TD-TC-017047.step3.cancellation.json<br>TC-017048 → TD-TC-017048.step1.auth-only.json, TD-TC-017048.step2.cancellation.json<br>TC-017049 → TD-TC-017049.step1.auth-only.json, TD-TC-017049.step2.cancellation.json, TD-TC-017049.step3.totals.json<br>TC-017056 → TD-TC-017056.step1.auth-only.json, TD-TC-017056.step2.cancellation.json<br>TC-017057 → TD-TC-017057.step1.auth-only.json, TD-TC-017057.step2.cancellation.json<br>TC-017060 → TD-TC-017060.step1.auth-only.json, TD-TC-017060.step2.cancellation.json<br>TC-017062 → TD-TC-017062.step1.auth-only.json, TD-TC-017062.step2.completion.json, TD-TC-017062.step3.reversal.json<br>TC-017063 → TD-TC-017063.step1.auth-only.json, TD-TC-017063.step2.completion.json, TD-TC-017063.step3.timeout-reversal.json<br>TC-017066 → TD-TC-017066.step1.auth-only.json, TD-TC-017066.step2.cancellation.json<br>TC-017068 → TD-TC-017068.step1.auth-only.json, TD-TC-017068.step2.cancellation.json, TD-TC-017068.step3.cancellation.json<br>TC-017069 → TD-TC-017069.step1.auth-only.json, TD-TC-017069.step2.cancellation.json<br>TC-017070 → TD-TC-017070.step1.auth-only.json, TD-TC-017070.step2.cancellation.json, TD-TC-017070.step3.totals.json<br>TC-017077 → TD-TC-017077.step1.auth-only.json, TD-TC-017077.step2.cancellation.json<br>TC-017078 → TD-TC-017078.step1.auth-only.json, TD-TC-017078.step2.cancellation.json<br>TC-017081 → TD-TC-017081.step1.auth-only.json, TD-TC-017081.step2.cancellation.json<br>TC-017083 → TD-TC-017083.step1.auth-only.json, TD-TC-017083.step2.completion.json, TD-TC-017083.step3.reversal.json<br>TC-017084 → TD-TC-017084.step1.auth-only.json, TD-TC-017084.step2.completion.json, TD-TC-017084.step3.timeout-reversal.json<br>TC-017087 → TD-TC-017087.step1.auth-only.json, TD-TC-017087.step2.cancellation.json<br>TC-017089 → TD-TC-017089.step1.auth-only.json, TD-TC-017089.step2.cancellation.json, TD-TC-017089.step3.cancellation.json<br>TC-017090 → TD-TC-017090.step1.auth-only.json, TD-TC-017090.step2.cancellation.json<br>TC-017091 → TD-TC-017091.step1.auth-only.json, TD-TC-017091.step2.cancellation.json, TD-TC-017091.step3.totals.json<br>TC-017098 → TD-TC-017098.step1.auth-only.json, TD-TC-017098.step2.cancellation.json<br>TC-017099 → TD-TC-017099.step1.auth-only.json, TD-TC-017099.step2.cancellation.json<br>TC-017102 → TD-TC-017102.step1.auth-only.json, TD-TC-017102.step2.cancellation.json<br>TC-017104 → TD-TC-017104.step1.auth-only.json, TD-TC-017104.step2.completion.json, TD-TC-017104.step3.reversal.json<br>TC-017105 → TD-TC-017105.step1.auth-only.json, TD-TC-017105.step2.completion.json, TD-TC-017105.step3.timeout-reversal.json<br>TC-017108 → TD-TC-017108.step1.auth-only.json, TD-TC-017108.step2.cancellation.json<br>TC-017110 → TD-TC-017110.step1.auth-only.json, TD-TC-017110.step2.cancellation.json, TD-TC-017110.step3.cancellation.json<br>TC-017111 → TD-TC-017111.step1.auth-only.json, TD-TC-017111.step2.cancellation.json<br>TC-017112 → TD-TC-017112.step1.auth-only.json, TD-TC-017112.step2.cancellation.json, TD-TC-017112.step3.totals.json<br>TC-017119 → TD-TC-017119.step1.auth-only.json, TD-TC-017119.step2.cancellation.json<br>TC-017120 → TD-TC-017120.step1.auth-only.json, TD-TC-017120.step2.cancellation.json<br>TC-017123 → TD-TC-017123.step1.auth-only.json, TD-TC-017123.step2.cancellation.json<br>TC-017125 → TD-TC-017125.step1.auth-only.json, TD-TC-017125.step2.completion.json, TD-TC-017125.step3.reversal.json<br>TC-017126 → TD-TC-017126.step1.auth-only.json, TD-TC-017126.step2.completion.json, TD-TC-017126.step3.timeout-reversal.json<br>TC-017129 → TD-TC-017129.step1.auth-only.json, TD-TC-017129.step2.cancellation.json<br>TC-017131 → TD-TC-017131.step1.auth-only.json, TD-TC-017131.step2.cancellation.json, TD-TC-017131.step3.cancellation.json<br>TC-017132 → TD-TC-017132.step1.auth-only.json, TD-TC-017132.step2.cancellation.json<br>TC-017133 → TD-TC-017133.step1.auth-only.json, TD-TC-017133.step2.cancellation.json, TD-TC-017133.step3.totals.json<br>TC-017140 → TD-TC-017140.step1.moto-auth-only.json, TD-TC-017140.step2.cancellation.json<br>TC-017141 → TD-TC-017141.step1.moto-auth-only.json, TD-TC-017141.step2.cancellation.json<br>TC-017144 → TD-TC-017144.step1.moto-auth-only.json, TD-TC-017144.step2.cancellation.json<br>TC-017146 → TD-TC-017146.step1.moto-auth-only.json, TD-TC-017146.step2.cancellation.json, TD-TC-017146.step3.cancellation.json<br>TC-017147 → TD-TC-017147.step1.moto-auth-only.json, TD-TC-017147.step2.cancellation.json<br>TC-017148 → TD-TC-017148.step1.moto-auth-only.json, TD-TC-017148.step2.cancellation.json, TD-TC-017148.step3.totals.json<br>TC-017159 → TD-TC-017159.step1.return.json, TD-TC-017159.step2.void-return.json<br>TC-017160 → TD-TC-017160.step1.return.json, TD-TC-017160.step2.void-return.json<br>TC-017161 → TD-TC-017161.step1.return.json, TD-TC-017161.step2.void-return.json<br>TC-017162 → TD-TC-017162.step1.return.json, TD-TC-017162.step2.void-return.json, TD-TC-017162.step3.void-return.json<br>TC-017163 → TD-TC-017163.step1.return.json, TD-TC-017163.step2.void-return.json, TD-TC-017163.step3.totals.json<br>TC-017167 → TD-TC-017167.step1.return.json, TD-TC-017167.step2.void-return.json<br>TC-017169 → TD-TC-017169.step1.return.json, TD-TC-017169.step2.void-return.json<br>TC-017170 → TD-TC-017170.step1.return.json, TD-TC-017170.step2.void-return.json<br>TC-017171 → TD-TC-017171.step1.return.json, TD-TC-017171.step2.void-return.json<br>TC-017172 → TD-TC-017172.step1.return.json, TD-TC-017172.step2.void-return.json, TD-TC-017172.step3.void-return.json<br>TC-017173 → TD-TC-017173.step1.return.json, TD-TC-017173.step2.void-return.json, TD-TC-017173.step3.totals.json<br>TC-017178 → TD-TC-017178.step1.return.json, TD-TC-017178.step2.void-return.json<br>TC-017179 → TD-TC-017179.step1.return.json, TD-TC-017179.step2.void-return.json<br>TC-017180 → TD-TC-017180.step1.return.json, TD-TC-017180.step2.void-return.json<br>TC-017181 → TD-TC-017181.step1.return.json, TD-TC-017181.step2.void-return.json, TD-TC-017181.step3.void-return.json<br>TC-017182 → TD-TC-017182.step1.return.json, TD-TC-017182.step2.void-return.json, TD-TC-017182.step3.totals.json<br>TC-017187 → TD-TC-017187.step1.return.json, TD-TC-017187.step2.void-return.json<br>TC-017188 → TD-TC-017188.step1.return.json, TD-TC-017188.step2.void-return.json<br>TC-017189 → TD-TC-017189.step1.return.json, TD-TC-017189.step2.void-return.json<br>TC-017190 → TD-TC-017190.step1.return.json, TD-TC-017190.step2.void-return.json, TD-TC-017190.step3.void-return.json<br>TC-017191 → TD-TC-017191.step1.return.json, TD-TC-017191.step2.void-return.json, TD-TC-017191.step3.totals.json<br>TC-017196 → TD-TC-017196.step1.return.json, TD-TC-017196.step2.void-return.json<br>TC-017197 → TD-TC-017197.step1.return.json, TD-TC-017197.step2.void-return.json<br>TC-017198 → TD-TC-017198.step1.return.json, TD-TC-017198.step2.void-return.json<br>TC-017199 → TD-TC-017199.step1.return.json, TD-TC-017199.step2.void-return.json, TD-TC-017199.step3.void-return.json<br>TC-017200 → TD-TC-017200.step1.return.json, TD-TC-017200.step2.void-return.json, TD-TC-017200.step3.totals.json<br>TC-017245 → TD-TC-017245.step1.purchase.json, TD-TC-017245.step2.reversal.json, TD-TC-017245.step3.reversal.json<br>TC-017248 → TD-TC-017248.step1.purchase.json, TD-TC-017248.step2.reversal.json, TD-TC-017248.step3.reversal.json<br>TC-017251 → TD-TC-017251.step1.purchase.json, TD-TC-017251.step2.reversal.json, TD-TC-017251.step3.reversal.json<br>TC-017254 → TD-TC-017254.step1.purchase.json, TD-TC-017254.step2.reversal.json, TD-TC-017254.step3.reversal.json<br>TC-017257 → TD-TC-017257.step1.purchase.json, TD-TC-017257.step2.reversal.json, TD-TC-017257.step3.reversal.json<br>TC-017275 → TD-TC-017275.step1.purchase.json, TD-TC-017275.step2.timeout-reversal.json<br>TC-017276 → TD-TC-017276.step1.purchase.json, TD-TC-017276.step2.timeout-reversal.json, TD-TC-017276.step3.timeout-reversal.json<br>TC-017277 → TD-TC-017277.step1.purchase.json, TD-TC-017277.step2.timeout-reversal.json<br>TC-017280 → TD-TC-017280.step1.purchase.json, TD-TC-017280.step2.timeout-reversal.json<br>TC-017281 → TD-TC-017281.step1.purchase.json, TD-TC-017281.step2.timeout-reversal.json, TD-TC-017281.step3.timeout-reversal.json<br>TC-017282 → TD-TC-017282.step1.purchase.json, TD-TC-017282.step2.timeout-reversal.json<br>TC-017285 → TD-TC-017285.step1.purchase.json, TD-TC-017285.step2.timeout-reversal.json<br>TC-017286 → TD-TC-017286.step1.purchase.json, TD-TC-017286.step2.timeout-reversal.json, TD-TC-017286.step3.timeout-reversal.json<br>TC-017287 → TD-TC-017287.step1.purchase.json, TD-TC-017287.step2.timeout-reversal.json<br>TC-017289 → TD-TC-017289.step1.auth-only.json, TD-TC-017289.step2.cancellation.json<br>TC-017292 → TD-TC-017292.step1.auth-only.json, TD-TC-017292.step2.cancellation.json<br>TC-017294 → TD-TC-017294.step1.auth-only.json, TD-TC-017294.step2.completion.json, TD-TC-017294.step3.timeout-reversal.json<br>TC-017297 → TD-TC-017297.step1.auth-only.json, TD-TC-017297.step2.cancellation.json<br>TC-017299 → TD-TC-017299.step1.auth-only.json, TD-TC-017299.step2.cancellation.json, TD-TC-017299.step3.cancellation.json<br>TC-017302 → TD-TC-017302.step1.auth-only.json, TD-TC-017302.step2.cancellation.json<br>TC-017304 → TD-TC-017304.step1.auth-only.json, TD-TC-017304.step2.completion.json, TD-TC-017304.step3.timeout-reversal.json<br>TC-017307 → TD-TC-017307.step1.auth-only.json, TD-TC-017307.step2.cancellation.json<br>TC-017309 → TD-TC-017309.step1.auth-only.json, TD-TC-017309.step2.cancellation.json, TD-TC-017309.step3.cancellation.json<br>TC-017312 → TD-TC-017312.step1.auth-only.json, TD-TC-017312.step2.cancellation.json<br>TC-017314 → TD-TC-017314.step1.auth-only.json, TD-TC-017314.step2.completion.json, TD-TC-017314.step3.timeout-reversal.json<br>TC-017317 → TD-TC-017317.step1.auth-only.json, TD-TC-017317.step2.cancellation.json<br>TC-017319 → TD-TC-017319.step1.auth-only.json, TD-TC-017319.step2.cancellation.json, TD-TC-017319.step3.cancellation.json<br>TC-017322 → TD-TC-017322.step1.purchase.json, TD-TC-017322.step2.timeout-reversal.json<br>TC-017323 → TD-TC-017323.step1.purchase.json, TD-TC-017323.step2.timeout-reversal.json, TD-TC-017323.step3.timeout-reversal.json<br>TC-017324 → TD-TC-017324.step1.purchase.json, TD-TC-017324.step2.timeout-reversal.json<br>TC-017327 → TD-TC-017327.step1.purchase.json, TD-TC-017327.step2.timeout-reversal.json<br>TC-017328 → TD-TC-017328.step1.purchase.json, TD-TC-017328.step2.timeout-reversal.json, TD-TC-017328.step3.timeout-reversal.json<br>TC-017329 → TD-TC-017329.step1.purchase.json, TD-TC-017329.step2.timeout-reversal.json<br>TC-017332 → TD-TC-017332.step1.purchase.json, TD-TC-017332.step2.timeout-reversal.json<br>TC-017333 → TD-TC-017333.step1.purchase.json, TD-TC-017333.step2.timeout-reversal.json, TD-TC-017333.step3.timeout-reversal.json<br>TC-017334 → TD-TC-017334.step1.purchase.json, TD-TC-017334.step2.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** follow-on expiry YYMM (2906)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016817.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168171`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`033`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `028` **Use Unique ID**: Length = **`001`**, Data = **`Y`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016817.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5568560259207989`**<br>• **Card Discretionary Block Data** = **`0629`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168171`**<br>• **Approval Number** = **`MNG7MV`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`073`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `029` **Universal Unique Identifier**: Length = **`041`**, Data = **`V258OZIT01QRAVV9MCI04B135KW5SWS24WA4AE6JC`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**What is wrong.** Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '0629' (June 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2906'; the file repeats '0629', which read as YYMM is month '29' - not a valid month. ❌<br>• **Actual** = `0629` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `2906` - the expiry as YYMM (the original's MMYY `0629` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** follow-on expiry YYMM (2906)<br><br>**Check by hand:** step 2, [TD-TC-016817.step2.reversal.json line 15](<../../../../30_11_11_full_run/moneris_canada_credit/test_data/TD-TC-016817.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**17 TCs** (Main)<br>TC-017050 → TD-TC-017050.step1.auth-only.json, TD-TC-017050.step2.completion.json, TD-TC-017050.step3.totals.json<br>TC-017051 → TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json<br>TC-017071 → TD-TC-017071.step1.auth-only.json, TD-TC-017071.step2.completion.json, TD-TC-017071.step3.totals.json<br>TC-017072 → TD-TC-017072.step1.auth-only.json, TD-TC-017072.step2.totals.json<br>TC-017092 → TD-TC-017092.step1.auth-only.json, TD-TC-017092.step2.completion.json, TD-TC-017092.step3.totals.json<br>TC-017093 → TD-TC-017093.step1.auth-only.json, TD-TC-017093.step2.totals.json<br>TC-017113 → TD-TC-017113.step1.auth-only.json, TD-TC-017113.step2.completion.json, TD-TC-017113.step3.totals.json<br>TC-017114 → TD-TC-017114.step1.auth-only.json, TD-TC-017114.step2.totals.json<br>TC-017134 → TD-TC-017134.step1.auth-only.json, TD-TC-017134.step2.completion.json, TD-TC-017134.step3.totals.json<br>TC-017135 → TD-TC-017135.step1.auth-only.json, TD-TC-017135.step2.totals.json<br>TC-017149 → TD-TC-017149.step1.moto-auth-only.json, TD-TC-017149.step2.completion.json, TD-TC-017149.step3.totals.json<br>TC-017150 → TD-TC-017150.step1.moto-auth-only.json, TD-TC-017150.step2.totals.json<br>TC-017163 → TD-TC-017163.step1.return.json, TD-TC-017163.step2.void-return.json, TD-TC-017163.step3.totals.json<br>TC-017173 → TD-TC-017173.step1.return.json, TD-TC-017173.step2.void-return.json, TD-TC-017173.step3.totals.json<br>TC-017182 → TD-TC-017182.step1.return.json, TD-TC-017182.step2.void-return.json, TD-TC-017182.step3.totals.json<br>TC-017191 → TD-TC-017191.step1.return.json, TD-TC-017191.step2.void-return.json, TD-TC-017191.step3.totals.json<br>TC-017200 → TD-TC-017200.step1.return.json, TD-TC-017200.step2.void-return.json, TD-TC-017200.step3.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** count 00001, amount 00001500, grand total 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017050** (BR14_TS7_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017050.step1.auth-only.json`, `TD-TC-017050.step2.completion.json`, `TD-TC-017050.step3.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-017050.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5568872320821429`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`170501`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-017050.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5568872320821429`**<br>• **Card Discretionary Block Data** = **`0327`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`170501`**<br>• **Approval Number** = **`AJO2UF`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 3 file: `TD-TC-017050.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`DEOUTCY3`**<br>• **Software Version** = **`BV55161D`**<br>• **Firmware Version** = **`20D7Y5IG`**<br>• **Sequence Number** = **`170502`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`CC  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** count 00001, amount 00001500, grand total 00001500<br><br>**Check by hand:** step 3, [TD-TC-017050.step3.totals.json line 5](<../../../../30_11_11_full_run/moneris_canada_credit/test_data/TD-TC-017050.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-017338 → TD-TC-017338.json<br>TC-017339 → TD-TC-017339.json<br>TC-017342 → TD-TC-017342.json<br>TC-017346 → TD-TC-017346.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>**What the checker reports:** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-017336.<br><br>**Fix:** 021<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6), Appendix I. Variable Information Data Layouts - Point-of-Service Entry Mode Information (Table 005): "Point-of-Service Entry Mode Information" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**ATL105 2026-3, PDF p.631** (printed Appendix J-1), Appendix J. Valid Point-of-Service Entry Mode Codes: "02 Magnetic stripe read with partial track data" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=631>)<br>
**ATL105 2026-3, PDF p.632** (printed Appendix J-2), Appendix J. Valid Point-of-Service Entry Mode Codes: "1 PIN entry capability (including both EMV Contact and Contactless)" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=632>)<br>
**ATL105 2026-3, PDF p.243** (printed 12-29): definition of Segment 111 12.10 Variable Information Data Segment (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=243>)<br>
**ATL105 2026-3, PDF p.548** (printed Appendix I-6): definition of Table 005 Point-of-Service Entry Mode (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=548>)<br>
**Compendium p.228**: Table 005 Point-of-Service Entry Mode, the table in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=228>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017338** (BR14_TS7_TC2)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Sequence Number sent empty → declined"*<br>**Goal:** Required field Sequence Number sent empty<br>**File:** `TD-TC-017338.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `066`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5567732997300043`**<br>• **Card Discretionary Block Data** = **`1128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`** ⚠️<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 4: Moneris Data Segment (Request) (Segment 135), Length `?`.**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**The question.** '021' has entry mode '02', which does not fit the MAGSTRIPE scenario (expected 90). ⚠️<br>• **Actual** = `021` ⚠️<br>• **Expected** = 021<br><br>**Corrected version.** 021<br><br>**Check by hand:** step 1, [TD-TC-017338.json line 27](<../../../../30_11_11_full_run/moneris_canada_credit/test_data/TD-TC-017338.json#L27>) → Variable Information Data Segment (Segment 111) → `VariableInformationSection[0]`

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**261 TCs** (Main)<br>TC-016818 → TD-TC-016818.json<br>TC-016820 → TD-TC-016820.json<br>TC-016821 → TD-TC-016821.json<br>TC-016822 → TD-TC-016822.json<br>TC-016823 → TD-TC-016823.json<br>TC-016824 → TD-TC-016824.json<br>TC-016826 → TD-TC-016826.json<br>TC-016827 → TD-TC-016827.json<br>TC-016828 → TD-TC-016828.json<br>TC-016829 → TD-TC-016829.json<br>TC-016832 → TD-TC-016832.step1.purchase.json, TD-TC-016832.step2.reversal.json<br>TC-016833 → TD-TC-016833.step1.purchase.json, TD-TC-016833.step2.reversal.json<br>TC-016834 → TD-TC-016834.step1.purchase.json, TD-TC-016834.step2.timeout-reversal.json<br>TC-016835 → TD-TC-016835.step1.purchase.json, TD-TC-016835.step2.timeout-reversal.json<br>TC-016836 → TD-TC-016836.json<br>TC-016838 → TD-TC-016838.json<br>TC-016839 → TD-TC-016839.json<br>TC-016841 → TD-TC-016841.step1.purchase.json, TD-TC-016841.step2.reversal.json<br>TC-016842 → TD-TC-016842.step1.purchase.json, TD-TC-016842.step2.timeout-reversal.json<br>TC-016843 → TD-TC-016843.step1.purchase.json, TD-TC-016843.step2.void.json<br>TC-016844 → TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json<br>TC-016845 → TD-TC-016845.step1.purchase.json, TD-TC-016845.step2.timeout-reversal.json, TD-TC-016845.step3.timeout-reversal.json<br>TC-016846 → TD-TC-016846.step1.purchase.json, TD-TC-016846.step2.timeout-reversal.json<br>TC-016847 → TD-TC-016847.step1.purchase.json, TD-TC-016847.step2.timeout-reversal.json<br>TC-016848 → TD-TC-016848.step1.purchase.json, TD-TC-016848.step2.timeout-reversal.json<br>TC-016849 → TD-TC-016849.step1.purchase.json, TD-TC-016849.step2.timeout-reversal.json<br>TC-016850 → TD-TC-016850.step1.purchase.json, TD-TC-016850.step2.timeout-reversal.json, TD-TC-016850.step3.timeout-reversal.json, TD-TC-016850.step4.timeout-reversal.json<br>TC-016851 → TD-TC-016851.step1.purchase.json, TD-TC-016851.step2.reversal.json, TD-TC-016851.step3.totals.json<br>TC-016852 → TD-TC-016852.step1.purchase.json, TD-TC-016852.step2.totals.json<br>TC-016853 → TD-TC-016853.json<br>TC-016854 → TD-TC-016854.json<br>TC-016857 → TD-TC-016857.json<br>TC-016858 → TD-TC-016858.json<br>TC-016859 → TD-TC-016859.json<br>TC-016861 → TD-TC-016861.json<br>TC-016862 → TD-TC-016862.json<br>TC-016863 → TD-TC-016863.json<br>TC-016864 → TD-TC-016864.json<br>TC-016865 → TD-TC-016865.json<br>TC-016867 → TD-TC-016867.json<br>TC-016868 → TD-TC-016868.json<br>TC-016869 → TD-TC-016869.json<br>TC-016870 → TD-TC-016870.json<br>TC-016873 → TD-TC-016873.step1.purchase.json, TD-TC-016873.step2.reversal.json<br>TC-016874 → TD-TC-016874.step1.purchase.json, TD-TC-016874.step2.reversal.json<br>TC-016875 → TD-TC-016875.step1.purchase.json, TD-TC-016875.step2.timeout-reversal.json<br>TC-016876 → TD-TC-016876.step1.purchase.json, TD-TC-016876.step2.timeout-reversal.json<br>TC-016877 → TD-TC-016877.json<br>TC-016879 → TD-TC-016879.json<br>TC-016880 → TD-TC-016880.json<br>TC-016881 → TD-TC-016881.step1.purchase.json, TD-TC-016881.step2.reversal.json<br>TC-016882 → TD-TC-016882.step1.purchase.json, TD-TC-016882.step2.timeout-reversal.json<br>TC-016883 → TD-TC-016883.step1.purchase.json, TD-TC-016883.step2.void.json<br>TC-016884 → TD-TC-016884.step1.purchase.json, TD-TC-016884.step2.split-tender.json<br>TC-016885 → TD-TC-016885.step1.purchase.json, TD-TC-016885.step2.timeout-reversal.json, TD-TC-016885.step3.timeout-reversal.json<br>TC-016886 → TD-TC-016886.step1.purchase.json, TD-TC-016886.step2.timeout-reversal.json<br>TC-016887 → TD-TC-016887.step1.purchase.json, TD-TC-016887.step2.timeout-reversal.json<br>TC-016888 → TD-TC-016888.step1.purchase.json, TD-TC-016888.step2.timeout-reversal.json<br>TC-016889 → TD-TC-016889.step1.purchase.json, TD-TC-016889.step2.timeout-reversal.json<br>TC-016890 → TD-TC-016890.step1.purchase.json, TD-TC-016890.step2.timeout-reversal.json, TD-TC-016890.step3.timeout-reversal.json, TD-TC-016890.step4.timeout-reversal.json<br>TC-016891 → TD-TC-016891.step1.purchase.json, TD-TC-016891.step2.reversal.json, TD-TC-016891.step3.totals.json<br>TC-016892 → TD-TC-016892.step1.purchase.json, TD-TC-016892.step2.totals.json<br>TC-016893 → TD-TC-016893.json<br>TC-016894 → TD-TC-016894.json<br>TC-016897 → TD-TC-016897.json<br>TC-016977 → TD-TC-016977.json<br>TC-016979 → TD-TC-016979.json<br>TC-016980 → TD-TC-016980.json<br>TC-016981 → TD-TC-016981.json<br>TC-016982 → TD-TC-016982.json<br>TC-016983 → TD-TC-016983.json<br>TC-016985 → TD-TC-016985.json<br>TC-016986 → TD-TC-016986.json<br>TC-016987 → TD-TC-016987.json<br>TC-016988 → TD-TC-016988.json<br>TC-016991 → TD-TC-016991.step1.purchase.json, TD-TC-016991.step2.reversal.json<br>TC-016992 → TD-TC-016992.step1.purchase.json, TD-TC-016992.step2.reversal.json<br>TC-016993 → TD-TC-016993.step1.purchase.json, TD-TC-016993.step2.timeout-reversal.json<br>TC-016994 → TD-TC-016994.step1.purchase.json, TD-TC-016994.step2.timeout-reversal.json<br>TC-016995 → TD-TC-016995.json<br>TC-016997 → TD-TC-016997.json<br>TC-016998 → TD-TC-016998.json<br>TC-016999 → TD-TC-016999.step1.purchase.json, TD-TC-016999.step2.reversal.json<br>TC-017000 → TD-TC-017000.step1.purchase.json, TD-TC-017000.step2.timeout-reversal.json<br>TC-017001 → TD-TC-017001.step1.purchase.json, TD-TC-017001.step2.void.json<br>TC-017002 → TD-TC-017002.step1.purchase.json, TD-TC-017002.step2.split-tender.json<br>TC-017003 → TD-TC-017003.step1.purchase.json, TD-TC-017003.step2.timeout-reversal.json, TD-TC-017003.step3.timeout-reversal.json<br>TC-017004 → TD-TC-017004.step1.purchase.json, TD-TC-017004.step2.timeout-reversal.json<br>TC-017005 → TD-TC-017005.step1.purchase.json, TD-TC-017005.step2.timeout-reversal.json<br>TC-017006 → TD-TC-017006.step1.purchase.json, TD-TC-017006.step2.timeout-reversal.json<br>TC-017007 → TD-TC-017007.step1.purchase.json, TD-TC-017007.step2.timeout-reversal.json<br>TC-017008 → TD-TC-017008.step1.purchase.json, TD-TC-017008.step2.timeout-reversal.json, TD-TC-017008.step3.timeout-reversal.json, TD-TC-017008.step4.timeout-reversal.json<br>TC-017009 → TD-TC-017009.step1.purchase.json, TD-TC-017009.step2.reversal.json, TD-TC-017009.step3.totals.json<br>TC-017010 → TD-TC-017010.step1.purchase.json, TD-TC-017010.step2.totals.json<br>TC-017011 → TD-TC-017011.json<br>TC-017012 → TD-TC-017012.json<br>TC-017015 → TD-TC-017015.json<br>TC-017032 → TD-TC-017032.step1.auth-only.json, TD-TC-017032.step2.cancellation.json<br>TC-017033 → TD-TC-017033.step1.auth-only.json, TD-TC-017033.step2.completion.json<br>TC-017034 → TD-TC-017034.json<br>TC-017035 → TD-TC-017035.step1.auth-only.json, TD-TC-017035.step2.cancellation.json<br>TC-017036 → TD-TC-017036.step1.auth-only.json, TD-TC-017036.step2.cancellation.json<br>TC-017037 → TD-TC-017037.step1.auth-only.json, TD-TC-017037.step2.completion.json<br>TC-017038 → TD-TC-017038.step1.auth-only.json, TD-TC-017038.step2.completion.json<br>TC-017039 → TD-TC-017039.step1.auth-only.json, TD-TC-017039.step2.cancellation.json<br>TC-017040 → TD-TC-017040.step1.auth-only.json, TD-TC-017040.step2.completion.json<br>TC-017041 → TD-TC-017041.step1.auth-only.json, TD-TC-017041.step2.completion.json, TD-TC-017041.step3.reversal.json<br>TC-017042 → TD-TC-017042.step1.auth-only.json, TD-TC-017042.step2.completion.json, TD-TC-017042.step3.timeout-reversal.json<br>TC-017043 → TD-TC-017043.step1.auth-only.json, TD-TC-017043.step2.completion.json<br>TC-017044 → TD-TC-017044.step1.auth-only.json, TD-TC-017044.step2.completion.json<br>TC-017045 → TD-TC-017045.step1.auth-only.json, TD-TC-017045.step2.cancellation.json<br>TC-017046 → TD-TC-017046.step1.auth-only.json, TD-TC-017046.step2.split-tender.json<br>TC-017047 → TD-TC-017047.step1.auth-only.json, TD-TC-017047.step2.cancellation.json, TD-TC-017047.step3.cancellation.json<br>TC-017048 → TD-TC-017048.step1.auth-only.json, TD-TC-017048.step2.cancellation.json<br>TC-017049 → TD-TC-017049.step1.auth-only.json, TD-TC-017049.step2.cancellation.json, TD-TC-017049.step3.totals.json<br>TC-017050 → TD-TC-017050.step1.auth-only.json, TD-TC-017050.step2.completion.json, TD-TC-017050.step3.totals.json<br>TC-017051 → TD-TC-017051.step1.auth-only.json, TD-TC-017051.step2.totals.json<br>TC-017055 → TD-TC-017055.json<br>TC-017056 → TD-TC-017056.step1.auth-only.json, TD-TC-017056.step2.cancellation.json<br>TC-017057 → TD-TC-017057.step1.auth-only.json, TD-TC-017057.step2.cancellation.json<br>TC-017058 → TD-TC-017058.step1.auth-only.json, TD-TC-017058.step2.completion.json<br>TC-017059 → TD-TC-017059.step1.auth-only.json, TD-TC-017059.step2.completion.json<br>TC-017060 → TD-TC-017060.step1.auth-only.json, TD-TC-017060.step2.cancellation.json<br>TC-017061 → TD-TC-017061.step1.auth-only.json, TD-TC-017061.step2.completion.json<br>TC-017062 → TD-TC-017062.step1.auth-only.json, TD-TC-017062.step2.completion.json, TD-TC-017062.step3.reversal.json<br>TC-017063 → TD-TC-017063.step1.auth-only.json, TD-TC-017063.step2.completion.json, TD-TC-017063.step3.timeout-reversal.json<br>TC-017064 → TD-TC-017064.step1.auth-only.json, TD-TC-017064.step2.completion.json<br>TC-017065 → TD-TC-017065.step1.auth-only.json, TD-TC-017065.step2.completion.json<br>TC-017066 → TD-TC-017066.step1.auth-only.json, TD-TC-017066.step2.cancellation.json<br>TC-017067 → TD-TC-017067.step1.auth-only.json, TD-TC-017067.step2.split-tender.json<br>TC-017068 → TD-TC-017068.step1.auth-only.json, TD-TC-017068.step2.cancellation.json, TD-TC-017068.step3.cancellation.json<br>TC-017069 → TD-TC-017069.step1.auth-only.json, TD-TC-017069.step2.cancellation.json<br>TC-017070 → TD-TC-017070.step1.auth-only.json, TD-TC-017070.step2.cancellation.json, TD-TC-017070.step3.totals.json<br>TC-017071 → TD-TC-017071.step1.auth-only.json, TD-TC-017071.step2.completion.json, TD-TC-017071.step3.totals.json<br>TC-017072 → TD-TC-017072.step1.auth-only.json, TD-TC-017072.step2.totals.json<br>TC-017118 → TD-TC-017118.json<br>TC-017119 → TD-TC-017119.step1.auth-only.json, TD-TC-017119.step2.cancellation.json<br>TC-017120 → TD-TC-017120.step1.auth-only.json, TD-TC-017120.step2.cancellation.json<br>TC-017121 → TD-TC-017121.step1.auth-only.json, TD-TC-017121.step2.completion.json<br>TC-017122 → TD-TC-017122.step1.auth-only.json, TD-TC-017122.step2.completion.json<br>TC-017123 → TD-TC-017123.step1.auth-only.json, TD-TC-017123.step2.cancellation.json<br>TC-017124 → TD-TC-017124.step1.auth-only.json, TD-TC-017124.step2.completion.json<br>TC-017125 → TD-TC-017125.step1.auth-only.json, TD-TC-017125.step2.completion.json, TD-TC-017125.step3.reversal.json<br>TC-017126 → TD-TC-017126.step1.auth-only.json, TD-TC-017126.step2.completion.json, TD-TC-017126.step3.timeout-reversal.json<br>TC-017127 → TD-TC-017127.step1.auth-only.json, TD-TC-017127.step2.completion.json<br>TC-017128 → TD-TC-017128.step1.auth-only.json, TD-TC-017128.step2.completion.json<br>TC-017129 → TD-TC-017129.step1.auth-only.json, TD-TC-017129.step2.cancellation.json<br>TC-017130 → TD-TC-017130.step1.auth-only.json, TD-TC-017130.step2.split-tender.json<br>TC-017131 → TD-TC-017131.step1.auth-only.json, TD-TC-017131.step2.cancellation.json, TD-TC-017131.step3.cancellation.json<br>TC-017132 → TD-TC-017132.step1.auth-only.json, TD-TC-017132.step2.cancellation.json<br>TC-017133 → TD-TC-017133.step1.auth-only.json, TD-TC-017133.step2.cancellation.json, TD-TC-017133.step3.totals.json<br>TC-017134 → TD-TC-017134.step1.auth-only.json, TD-TC-017134.step2.completion.json, TD-TC-017134.step3.totals.json<br>TC-017135 → TD-TC-017135.step1.auth-only.json, TD-TC-017135.step2.totals.json<br>TC-017154 → TD-TC-017154.json<br>TC-017155 → TD-TC-017155.json<br>TC-017157 → TD-TC-017157.json<br>TC-017158 → TD-TC-017158.json<br>TC-017159 → TD-TC-017159.step1.return.json, TD-TC-017159.step2.void-return.json<br>TC-017160 → TD-TC-017160.step1.return.json, TD-TC-017160.step2.void-return.json<br>TC-017161 → TD-TC-017161.step1.return.json, TD-TC-017161.step2.void-return.json<br>TC-017162 → TD-TC-017162.step1.return.json, TD-TC-017162.step2.void-return.json, TD-TC-017162.step3.void-return.json<br>TC-017163 → TD-TC-017163.step1.return.json, TD-TC-017163.step2.void-return.json, TD-TC-017163.step3.totals.json<br>TC-017164 → TD-TC-017164.step1.return.json, TD-TC-017164.step2.totals.json<br>TC-017167 → TD-TC-017167.step1.return.json, TD-TC-017167.step2.void-return.json<br>TC-017168 → TD-TC-017168.json<br>TC-017169 → TD-TC-017169.step1.return.json, TD-TC-017169.step2.void-return.json<br>TC-017170 → TD-TC-017170.step1.return.json, TD-TC-017170.step2.void-return.json<br>TC-017171 → TD-TC-017171.step1.return.json, TD-TC-017171.step2.void-return.json<br>TC-017172 → TD-TC-017172.step1.return.json, TD-TC-017172.step2.void-return.json, TD-TC-017172.step3.void-return.json<br>TC-017173 → TD-TC-017173.step1.return.json, TD-TC-017173.step2.void-return.json, TD-TC-017173.step3.totals.json<br>TC-017174 → TD-TC-017174.step1.return.json, TD-TC-017174.step2.totals.json<br>TC-017195 → TD-TC-017195.json<br>TC-017196 → TD-TC-017196.step1.return.json, TD-TC-017196.step2.void-return.json<br>TC-017197 → TD-TC-017197.step1.return.json, TD-TC-017197.step2.void-return.json<br>TC-017198 → TD-TC-017198.step1.return.json, TD-TC-017198.step2.void-return.json<br>TC-017199 → TD-TC-017199.step1.return.json, TD-TC-017199.step2.void-return.json, TD-TC-017199.step3.void-return.json<br>TC-017200 → TD-TC-017200.step1.return.json, TD-TC-017200.step2.void-return.json, TD-TC-017200.step3.totals.json<br>TC-017201 → TD-TC-017201.step1.return.json, TD-TC-017201.step2.totals.json<br>TC-017204 → TD-TC-017204.json<br>TC-017205 → TD-TC-017205.step1.balance-inquiry.json, TD-TC-017205.step2.totals.json<br>TC-017208 → TD-TC-017208.json<br>TC-017209 → TD-TC-017209.step1.balance-inquiry.json, TD-TC-017209.step2.totals.json<br>TC-017220 → TD-TC-017220.json<br>TC-017221 → TD-TC-017221.step1.balance-inquiry.json, TD-TC-017221.step2.totals.json<br>TC-017224 → TD-TC-017224.json<br>TC-017226 → TD-TC-017226.json<br>TC-017232 → TD-TC-017232.json<br>TC-017234 → TD-TC-017234.json<br>TC-017236 → TD-TC-017236.json<br>TC-017242 → TD-TC-017242.json<br>TC-017244 → TD-TC-017244.json<br>TC-017245 → TD-TC-017245.step1.purchase.json, TD-TC-017245.step2.reversal.json, TD-TC-017245.step3.reversal.json<br>TC-017247 → TD-TC-017247.json<br>TC-017248 → TD-TC-017248.step1.purchase.json, TD-TC-017248.step2.reversal.json, TD-TC-017248.step3.reversal.json<br>TC-017256 → TD-TC-017256.json<br>TC-017257 → TD-TC-017257.step1.purchase.json, TD-TC-017257.step2.reversal.json, TD-TC-017257.step3.reversal.json<br>TC-017259 → TD-TC-017259.json<br>TC-017261 → TD-TC-017261.json<br>TC-017267 → TD-TC-017267.json<br>TC-017269 → TD-TC-017269.json<br>TC-017270 → TD-TC-017270.json<br>TC-017273 → TD-TC-017273.json<br>TC-017274 → TD-TC-017274.json<br>TC-017275 → TD-TC-017275.step1.purchase.json, TD-TC-017275.step2.timeout-reversal.json<br>TC-017276 → TD-TC-017276.step1.purchase.json, TD-TC-017276.step2.timeout-reversal.json, TD-TC-017276.step3.timeout-reversal.json<br>TC-017277 → TD-TC-017277.step1.purchase.json, TD-TC-017277.step2.timeout-reversal.json<br>TC-017279 → TD-TC-017279.json<br>TC-017280 → TD-TC-017280.step1.purchase.json, TD-TC-017280.step2.timeout-reversal.json<br>TC-017281 → TD-TC-017281.step1.purchase.json, TD-TC-017281.step2.timeout-reversal.json, TD-TC-017281.step3.timeout-reversal.json<br>TC-017282 → TD-TC-017282.step1.purchase.json, TD-TC-017282.step2.timeout-reversal.json<br>TC-017284 → TD-TC-017284.json<br>TC-017285 → TD-TC-017285.step1.purchase.json, TD-TC-017285.step2.timeout-reversal.json<br>TC-017286 → TD-TC-017286.step1.purchase.json, TD-TC-017286.step2.timeout-reversal.json, TD-TC-017286.step3.timeout-reversal.json<br>TC-017287 → TD-TC-017287.step1.purchase.json, TD-TC-017287.step2.timeout-reversal.json<br>TC-017289 → TD-TC-017289.step1.auth-only.json, TD-TC-017289.step2.cancellation.json<br>TC-017290 → TD-TC-017290.step1.auth-only.json, TD-TC-017290.step2.completion.json<br>TC-017291 → TD-TC-017291.json<br>TC-017292 → TD-TC-017292.step1.auth-only.json, TD-TC-017292.step2.cancellation.json<br>TC-017293 → TD-TC-017293.step1.auth-only.json, TD-TC-017293.step2.completion.json<br>TC-017294 → TD-TC-017294.step1.auth-only.json, TD-TC-017294.step2.completion.json, TD-TC-017294.step3.timeout-reversal.json<br>TC-017295 → TD-TC-017295.step1.auth-only.json, TD-TC-017295.step2.completion.json<br>TC-017296 → TD-TC-017296.step1.auth-only.json, TD-TC-017296.step2.completion.json<br>TC-017297 → TD-TC-017297.step1.auth-only.json, TD-TC-017297.step2.cancellation.json<br>TC-017298 → TD-TC-017298.step1.auth-only.json, TD-TC-017298.step2.split-tender.json<br>TC-017299 → TD-TC-017299.step1.auth-only.json, TD-TC-017299.step2.cancellation.json, TD-TC-017299.step3.cancellation.json<br>TC-017301 → TD-TC-017301.json<br>TC-017302 → TD-TC-017302.step1.auth-only.json, TD-TC-017302.step2.cancellation.json<br>TC-017303 → TD-TC-017303.step1.auth-only.json, TD-TC-017303.step2.completion.json<br>TC-017304 → TD-TC-017304.step1.auth-only.json, TD-TC-017304.step2.completion.json, TD-TC-017304.step3.timeout-reversal.json<br>TC-017305 → TD-TC-017305.step1.auth-only.json, TD-TC-017305.step2.completion.json<br>TC-017306 → TD-TC-017306.step1.auth-only.json, TD-TC-017306.step2.completion.json<br>TC-017307 → TD-TC-017307.step1.auth-only.json, TD-TC-017307.step2.cancellation.json<br>TC-017308 → TD-TC-017308.step1.auth-only.json, TD-TC-017308.step2.split-tender.json<br>TC-017309 → TD-TC-017309.step1.auth-only.json, TD-TC-017309.step2.cancellation.json, TD-TC-017309.step3.cancellation.json<br>TC-017311 → TD-TC-017311.json<br>TC-017312 → TD-TC-017312.step1.auth-only.json, TD-TC-017312.step2.cancellation.json<br>TC-017313 → TD-TC-017313.step1.auth-only.json, TD-TC-017313.step2.completion.json<br>TC-017314 → TD-TC-017314.step1.auth-only.json, TD-TC-017314.step2.completion.json, TD-TC-017314.step3.timeout-reversal.json<br>TC-017315 → TD-TC-017315.step1.auth-only.json, TD-TC-017315.step2.completion.json<br>TC-017316 → TD-TC-017316.step1.auth-only.json, TD-TC-017316.step2.completion.json<br>TC-017317 → TD-TC-017317.step1.auth-only.json, TD-TC-017317.step2.cancellation.json<br>TC-017318 → TD-TC-017318.step1.auth-only.json, TD-TC-017318.step2.split-tender.json<br>TC-017319 → TD-TC-017319.step1.auth-only.json, TD-TC-017319.step2.cancellation.json, TD-TC-017319.step3.cancellation.json<br>TC-017321 → TD-TC-017321.json<br>TC-017322 → TD-TC-017322.step1.purchase.json, TD-TC-017322.step2.timeout-reversal.json<br>TC-017323 → TD-TC-017323.step1.purchase.json, TD-TC-017323.step2.timeout-reversal.json, TD-TC-017323.step3.timeout-reversal.json<br>TC-017324 → TD-TC-017324.step1.purchase.json, TD-TC-017324.step2.timeout-reversal.json<br>TC-017326 → TD-TC-017326.json<br>TC-017327 → TD-TC-017327.step1.purchase.json, TD-TC-017327.step2.timeout-reversal.json<br>TC-017328 → TD-TC-017328.step1.purchase.json, TD-TC-017328.step2.timeout-reversal.json, TD-TC-017328.step3.timeout-reversal.json<br>TC-017329 → TD-TC-017329.step1.purchase.json, TD-TC-017329.step2.timeout-reversal.json<br>TC-017331 → TD-TC-017331.json<br>TC-017332 → TD-TC-017332.step1.purchase.json, TD-TC-017332.step2.timeout-reversal.json<br>TC-017333 → TD-TC-017333.step1.purchase.json, TD-TC-017333.step2.timeout-reversal.json, TD-TC-017333.step3.timeout-reversal.json<br>TC-017334 → TD-TC-017334.step1.purchase.json, TD-TC-017334.step2.timeout-reversal.json<br>TC-017336 → TD-TC-017336.json<br>TC-017338 → TD-TC-017338.json<br>TC-017339 → TD-TC-017339.json<br>TC-017341 → TD-TC-017341.json<br>TC-017342 → TD-TC-017342.json<br>TC-017346 → TD-TC-017346.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0627' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016817.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016818** (BR14_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016818.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560936746036165`**<br>• **Card Discretionary Block Data** = **`0627`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 4: Moneris Data Segment (Request) (Segment 135), Length `?`.**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**The question.** '0627' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0627` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-016818.json line 15](<../../../../30_11_11_full_run/moneris_canada_credit/test_data/TD-TC-016818.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**12 TCs** (Main)<br>TC-016884 → TD-TC-016884.step1.purchase.json, TD-TC-016884.step2.split-tender.json<br>TC-016924 → TD-TC-016924.step1.purchase.json, TD-TC-016924.step2.split-tender.json<br>TC-016963 → TD-TC-016963.step1.purchase.json, TD-TC-016963.step2.split-tender.json<br>TC-017002 → TD-TC-017002.step1.purchase.json, TD-TC-017002.step2.split-tender.json<br>TC-017046 → TD-TC-017046.step1.auth-only.json, TD-TC-017046.step2.split-tender.json<br>TC-017067 → TD-TC-017067.step1.auth-only.json, TD-TC-017067.step2.split-tender.json<br>TC-017088 → TD-TC-017088.step1.auth-only.json, TD-TC-017088.step2.split-tender.json<br>TC-017109 → TD-TC-017109.step1.auth-only.json, TD-TC-017109.step2.split-tender.json<br>TC-017130 → TD-TC-017130.step1.auth-only.json, TD-TC-017130.step2.split-tender.json<br>TC-017298 → TD-TC-017298.step1.auth-only.json, TD-TC-017298.step2.split-tender.json<br>TC-017308 → TD-TC-017308.step1.auth-only.json, TD-TC-017308.step2.split-tender.json<br>TC-017318 → TD-TC-017318.step1.auth-only.json, TD-TC-017318.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Test data does not meet a rule check written in its own test case)<br>`D-07`

</td>
<td align="left" valign="top">

**Test data does not meet a rule check written in its own test case.**<br><br>**What the checker reports:** The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5532939588194832' vs step 1 '5532939588194832'.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-016844.<br><br>**Fix:** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016884** (BR14_TS2_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partly paid → remaining balance on a second card (split payment)<br>**File:** `TD-TC-016884.step1.purchase.json`, `TD-TC-016884.step2.split-tender.json`, status `blocked_verification`<br><br>**Step 1 file: `TD-TC-016884.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532939588194832`** ⚠️<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168841`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016884.step2.split-tender.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`071`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532939588194832`** ⚠️<br>• **Card Discretionary Block Data** = **`0931`**<br>• **Nonfuel Amount** = **`750`**<br>• **Sequence Number** = **`168842`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**The question.** The test case asserts 'split tender: a different form of payment pays the remaining balance (p.84, p.87)' (value_differs_from_step, expect hold), but in the test data: Account Number step 2 '5532939588194832' vs step 1 '5532939588194832'. ⚠️<br>• **Actual** = `rule_checks SPLIT-TENDER-CARD-B (step 2)` = `null` ⚠️<br>• **Expected** = Correct the test data (or the rule check) so that the assertion holds.<br><br>**Corrected version.** Correct the test data (or the rule check) so that the assertion holds.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 56](<../../../../30_11_11_full_run/moneris_canada_credit/test_cases/test_cases.jsonl#L56>)) → `rule_checks SPLIT-TENDER-CARD-B (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**5 TCs** (Main)<br>TC-017072 → TD-TC-017072.step1.auth-only.json, TD-TC-017072.step2.totals.json<br>TC-017093 → TD-TC-017093.step1.auth-only.json, TD-TC-017093.step2.totals.json<br>TC-017114 → TD-TC-017114.step1.auth-only.json, TD-TC-017114.step2.totals.json<br>TC-017135 → TD-TC-017135.step1.auth-only.json, TD-TC-017135.step2.totals.json<br>TC-017150 → TD-TC-017150.step1.moto-auth-only.json, TD-TC-017150.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator))<br>`D-11`

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>**What the checker reports:** 'AO  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-017051.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017072** (BR14_TS8_TC18)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-017072.step1.auth-only.json`, `TD-TC-017072.step2.totals.json`, status `requires_review`<br><br>**Step 1 file: `TD-TC-017072.step1.auth-only.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `020`<br>• **Account Number** = **`5563782923092879`**<br>• **Card Discretionary Block Data** = **`1131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`170721`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`911`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-017072.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`HHG7INEM`**<br>• **Software Version** = **`62M8EGIR`**<br>• **Firmware Version** = **`XAUMYWMP`**<br>• **Sequence Number** = **`170722`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br>• **Card Label** = **`AO  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'AO  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `AO  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-017072.step2.totals.json line 20](<../../../../30_11_11_full_run/moneris_canada_credit/test_data/TD-TC-017072.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**174 TCs** (Main)<br>TC-016841 → TD-TC-016841.step1.purchase.json, TD-TC-016841.step2.reversal.json<br>TC-016842 → TD-TC-016842.step1.purchase.json, TD-TC-016842.step2.timeout-reversal.json<br>TC-016843 → TD-TC-016843.step1.purchase.json, TD-TC-016843.step2.void.json<br>TC-016845 → TD-TC-016845.step1.purchase.json, TD-TC-016845.step2.timeout-reversal.json, TD-TC-016845.step3.timeout-reversal.json<br>TC-016847 → TD-TC-016847.step1.purchase.json, TD-TC-016847.step2.timeout-reversal.json<br>TC-016848 → TD-TC-016848.step1.purchase.json, TD-TC-016848.step2.timeout-reversal.json<br>TC-016849 → TD-TC-016849.step1.purchase.json, TD-TC-016849.step2.timeout-reversal.json<br>TC-016850 → TD-TC-016850.step1.purchase.json, TD-TC-016850.step2.timeout-reversal.json, TD-TC-016850.step3.timeout-reversal.json, TD-TC-016850.step4.timeout-reversal.json<br>TC-016851 → TD-TC-016851.step1.purchase.json, TD-TC-016851.step2.reversal.json, TD-TC-016851.step3.totals.json<br>TC-016858 → TD-TC-016858.json<br>TC-016881 → TD-TC-016881.step1.purchase.json, TD-TC-016881.step2.reversal.json<br>TC-016882 → TD-TC-016882.step1.purchase.json, TD-TC-016882.step2.timeout-reversal.json<br>TC-016883 → TD-TC-016883.step1.purchase.json, TD-TC-016883.step2.void.json<br>TC-016885 → TD-TC-016885.step1.purchase.json, TD-TC-016885.step2.timeout-reversal.json, TD-TC-016885.step3.timeout-reversal.json<br>TC-016887 → TD-TC-016887.step1.purchase.json, TD-TC-016887.step2.timeout-reversal.json<br>TC-016888 → TD-TC-016888.step1.purchase.json, TD-TC-016888.step2.timeout-reversal.json<br>TC-016889 → TD-TC-016889.step1.purchase.json, TD-TC-016889.step2.timeout-reversal.json<br>TC-016890 → TD-TC-016890.step1.purchase.json, TD-TC-016890.step2.timeout-reversal.json, TD-TC-016890.step3.timeout-reversal.json, TD-TC-016890.step4.timeout-reversal.json<br>TC-016891 → TD-TC-016891.step1.purchase.json, TD-TC-016891.step2.reversal.json, TD-TC-016891.step3.totals.json<br>TC-016921 → TD-TC-016921.step1.purchase.json, TD-TC-016921.step2.reversal.json<br>TC-016922 → TD-TC-016922.step1.purchase.json, TD-TC-016922.step2.timeout-reversal.json<br>TC-016923 → TD-TC-016923.step1.purchase.json, TD-TC-016923.step2.void.json<br>TC-016925 → TD-TC-016925.step1.purchase.json, TD-TC-016925.step2.timeout-reversal.json, TD-TC-016925.step3.timeout-reversal.json<br>TC-016927 → TD-TC-016927.step1.purchase.json, TD-TC-016927.step2.timeout-reversal.json<br>TC-016928 → TD-TC-016928.step1.purchase.json, TD-TC-016928.step2.timeout-reversal.json<br>TC-016929 → TD-TC-016929.step1.purchase.json, TD-TC-016929.step2.timeout-reversal.json<br>TC-016930 → TD-TC-016930.step1.purchase.json, TD-TC-016930.step2.timeout-reversal.json, TD-TC-016930.step3.timeout-reversal.json, TD-TC-016930.step4.timeout-reversal.json<br>TC-016931 → TD-TC-016931.step1.purchase.json, TD-TC-016931.step2.reversal.json, TD-TC-016931.step3.totals.json<br>TC-016960 → TD-TC-016960.step1.purchase.json, TD-TC-016960.step2.reversal.json<br>TC-016961 → TD-TC-016961.step1.purchase.json, TD-TC-016961.step2.timeout-reversal.json<br>TC-016962 → TD-TC-016962.step1.purchase.json, TD-TC-016962.step2.void.json<br>TC-016964 → TD-TC-016964.step1.purchase.json, TD-TC-016964.step2.timeout-reversal.json, TD-TC-016964.step3.timeout-reversal.json<br>TC-016966 → TD-TC-016966.step1.purchase.json, TD-TC-016966.step2.timeout-reversal.json<br>TC-016967 → TD-TC-016967.step1.purchase.json, TD-TC-016967.step2.timeout-reversal.json<br>TC-016968 → TD-TC-016968.step1.purchase.json, TD-TC-016968.step2.timeout-reversal.json<br>TC-016969 → TD-TC-016969.step1.purchase.json, TD-TC-016969.step2.timeout-reversal.json, TD-TC-016969.step3.timeout-reversal.json, TD-TC-016969.step4.timeout-reversal.json<br>TC-016970 → TD-TC-016970.step1.purchase.json, TD-TC-016970.step2.reversal.json, TD-TC-016970.step3.totals.json<br>TC-016999 → TD-TC-016999.step1.purchase.json, TD-TC-016999.step2.reversal.json<br>TC-017000 → TD-TC-017000.step1.purchase.json, TD-TC-017000.step2.timeout-reversal.json<br>TC-017001 → TD-TC-017001.step1.purchase.json, TD-TC-017001.step2.void.json<br>TC-017003 → TD-TC-017003.step1.purchase.json, TD-TC-017003.step2.timeout-reversal.json, TD-TC-017003.step3.timeout-reversal.json<br>TC-017005 → TD-TC-017005.step1.purchase.json, TD-TC-017005.step2.timeout-reversal.json<br>TC-017006 → TD-TC-017006.step1.purchase.json, TD-TC-017006.step2.timeout-reversal.json<br>TC-017007 → TD-TC-017007.step1.purchase.json, TD-TC-017007.step2.timeout-reversal.json<br>TC-017008 → TD-TC-017008.step1.purchase.json, TD-TC-017008.step2.timeout-reversal.json, TD-TC-017008.step3.timeout-reversal.json, TD-TC-017008.step4.timeout-reversal.json<br>TC-017009 → TD-TC-017009.step1.purchase.json, TD-TC-017009.step2.reversal.json, TD-TC-017009.step3.totals.json<br>TC-017016 → TD-TC-017016.step1.moto-purchase.json, TD-TC-017016.step2.moto-reversal.json<br>TC-017023 → TD-TC-017023.step1.moto-purchase.json, TD-TC-017023.step2.moto-reversal.json<br>TC-017024 → TD-TC-017024.step1.moto-purchase.json, TD-TC-017024.step2.timeout-reversal.json<br>TC-017025 → TD-TC-017025.step1.moto-purchase.json, TD-TC-017025.step2.moto-reversal.json, TD-TC-017025.step3.moto-reversal.json<br>TC-017026 → TD-TC-017026.step1.moto-purchase.json, TD-TC-017026.step2.timeout-reversal.json, TD-TC-017026.step3.timeout-reversal.json<br>TC-017027 → TD-TC-017027.step1.moto-purchase.json, TD-TC-017027.step2.timeout-reversal.json<br>TC-017028 → TD-TC-017028.step1.moto-purchase.json, TD-TC-017028.step2.moto-reversal.json, TD-TC-017028.step3.totals.json<br>TC-017032 → TD-TC-017032.step1.auth-only.json, TD-TC-017032.step2.cancellation.json<br>TC-017039 → TD-TC-017039.step1.auth-only.json, TD-TC-017039.step2.cancellation.json<br>TC-017041 → TD-TC-017041.step1.auth-only.json, TD-TC-017041.step2.completion.json, TD-TC-017041.step3.reversal.json<br>TC-017042 → TD-TC-017042.step1.auth-only.json, TD-TC-017042.step2.completion.json, TD-TC-017042.step3.timeout-reversal.json<br>TC-017045 → TD-TC-017045.step1.auth-only.json, TD-TC-017045.step2.cancellation.json<br>TC-017047 → TD-TC-017047.step1.auth-only.json, TD-TC-017047.step2.cancellation.json, TD-TC-017047.step3.cancellation.json<br>TC-017048 → TD-TC-017048.step1.auth-only.json, TD-TC-017048.step2.cancellation.json<br>TC-017049 → TD-TC-017049.step1.auth-only.json, TD-TC-017049.step2.cancellation.json, TD-TC-017049.step3.totals.json<br>TC-017060 → TD-TC-017060.step1.auth-only.json, TD-TC-017060.step2.cancellation.json<br>TC-017062 → TD-TC-017062.step1.auth-only.json, TD-TC-017062.step2.completion.json, TD-TC-017062.step3.reversal.json<br>TC-017063 → TD-TC-017063.step1.auth-only.json, TD-TC-017063.step2.completion.json, TD-TC-017063.step3.timeout-reversal.json<br>TC-017066 → TD-TC-017066.step1.auth-only.json, TD-TC-017066.step2.cancellation.json<br>TC-017068 → TD-TC-017068.step1.auth-only.json, TD-TC-017068.step2.cancellation.json, TD-TC-017068.step3.cancellation.json<br>TC-017069 → TD-TC-017069.step1.auth-only.json, TD-TC-017069.step2.cancellation.json<br>TC-017070 → TD-TC-017070.step1.auth-only.json, TD-TC-017070.step2.cancellation.json, TD-TC-017070.step3.totals.json<br>TC-017081 → TD-TC-017081.step1.auth-only.json, TD-TC-017081.step2.cancellation.json<br>TC-017083 → TD-TC-017083.step1.auth-only.json, TD-TC-017083.step2.completion.json, TD-TC-017083.step3.reversal.json<br>TC-017084 → TD-TC-017084.step1.auth-only.json, TD-TC-017084.step2.completion.json, TD-TC-017084.step3.timeout-reversal.json<br>TC-017087 → TD-TC-017087.step1.auth-only.json, TD-TC-017087.step2.cancellation.json<br>TC-017089 → TD-TC-017089.step1.auth-only.json, TD-TC-017089.step2.cancellation.json, TD-TC-017089.step3.cancellation.json<br>TC-017090 → TD-TC-017090.step1.auth-only.json, TD-TC-017090.step2.cancellation.json<br>TC-017091 → TD-TC-017091.step1.auth-only.json, TD-TC-017091.step2.cancellation.json, TD-TC-017091.step3.totals.json<br>TC-017102 → TD-TC-017102.step1.auth-only.json, TD-TC-017102.step2.cancellation.json<br>TC-017104 → TD-TC-017104.step1.auth-only.json, TD-TC-017104.step2.completion.json, TD-TC-017104.step3.reversal.json<br>TC-017105 → TD-TC-017105.step1.auth-only.json, TD-TC-017105.step2.completion.json, TD-TC-017105.step3.timeout-reversal.json<br>TC-017108 → TD-TC-017108.step1.auth-only.json, TD-TC-017108.step2.cancellation.json<br>TC-017110 → TD-TC-017110.step1.auth-only.json, TD-TC-017110.step2.cancellation.json, TD-TC-017110.step3.cancellation.json<br>TC-017111 → TD-TC-017111.step1.auth-only.json, TD-TC-017111.step2.cancellation.json<br>TC-017112 → TD-TC-017112.step1.auth-only.json, TD-TC-017112.step2.cancellation.json, TD-TC-017112.step3.totals.json<br>TC-017123 → TD-TC-017123.step1.auth-only.json, TD-TC-017123.step2.cancellation.json<br>TC-017125 → TD-TC-017125.step1.auth-only.json, TD-TC-017125.step2.completion.json, TD-TC-017125.step3.reversal.json<br>TC-017126 → TD-TC-017126.step1.auth-only.json, TD-TC-017126.step2.completion.json, TD-TC-017126.step3.timeout-reversal.json<br>TC-017129 → TD-TC-017129.step1.auth-only.json, TD-TC-017129.step2.cancellation.json<br>TC-017131 → TD-TC-017131.step1.auth-only.json, TD-TC-017131.step2.cancellation.json, TD-TC-017131.step3.cancellation.json<br>TC-017132 → TD-TC-017132.step1.auth-only.json, TD-TC-017132.step2.cancellation.json<br>TC-017133 → TD-TC-017133.step1.auth-only.json, TD-TC-017133.step2.cancellation.json, TD-TC-017133.step3.totals.json<br>TC-017144 → TD-TC-017144.step1.moto-auth-only.json, TD-TC-017144.step2.cancellation.json<br>TC-017146 → TD-TC-017146.step1.moto-auth-only.json, TD-TC-017146.step2.cancellation.json, TD-TC-017146.step3.cancellation.json<br>TC-017147 → TD-TC-017147.step1.moto-auth-only.json, TD-TC-017147.step2.cancellation.json<br>TC-017148 → TD-TC-017148.step1.moto-auth-only.json, TD-TC-017148.step2.cancellation.json, TD-TC-017148.step3.totals.json<br>TC-017158 → TD-TC-017158.json<br>TC-017159 → TD-TC-017159.step1.return.json, TD-TC-017159.step2.void-return.json<br>TC-017160 → TD-TC-017160.step1.return.json, TD-TC-017160.step2.void-return.json<br>TC-017161 → TD-TC-017161.step1.return.json, TD-TC-017161.step2.void-return.json<br>TC-017162 → TD-TC-017162.step1.return.json, TD-TC-017162.step2.void-return.json, TD-TC-017162.step3.void-return.json<br>TC-017163 → TD-TC-017163.step1.return.json, TD-TC-017163.step2.void-return.json, TD-TC-017163.step3.totals.json<br>TC-017164 → TD-TC-017164.step1.return.json, TD-TC-017164.step2.totals.json<br>TC-017167 → TD-TC-017167.step1.return.json, TD-TC-017167.step2.void-return.json<br>TC-017168 → TD-TC-017168.json<br>TC-017169 → TD-TC-017169.step1.return.json, TD-TC-017169.step2.void-return.json<br>TC-017170 → TD-TC-017170.step1.return.json, TD-TC-017170.step2.void-return.json<br>TC-017171 → TD-TC-017171.step1.return.json, TD-TC-017171.step2.void-return.json<br>TC-017172 → TD-TC-017172.step1.return.json, TD-TC-017172.step2.void-return.json, TD-TC-017172.step3.void-return.json<br>TC-017173 → TD-TC-017173.step1.return.json, TD-TC-017173.step2.void-return.json, TD-TC-017173.step3.totals.json<br>TC-017174 → TD-TC-017174.step1.return.json, TD-TC-017174.step2.totals.json<br>TC-017177 → TD-TC-017177.json<br>TC-017178 → TD-TC-017178.step1.return.json, TD-TC-017178.step2.void-return.json<br>TC-017179 → TD-TC-017179.step1.return.json, TD-TC-017179.step2.void-return.json<br>TC-017180 → TD-TC-017180.step1.return.json, TD-TC-017180.step2.void-return.json<br>TC-017181 → TD-TC-017181.step1.return.json, TD-TC-017181.step2.void-return.json, TD-TC-017181.step3.void-return.json<br>TC-017182 → TD-TC-017182.step1.return.json, TD-TC-017182.step2.void-return.json, TD-TC-017182.step3.totals.json<br>TC-017183 → TD-TC-017183.step1.return.json, TD-TC-017183.step2.totals.json<br>TC-017186 → TD-TC-017186.json<br>TC-017187 → TD-TC-017187.step1.return.json, TD-TC-017187.step2.void-return.json<br>TC-017188 → TD-TC-017188.step1.return.json, TD-TC-017188.step2.void-return.json<br>TC-017189 → TD-TC-017189.step1.return.json, TD-TC-017189.step2.void-return.json<br>TC-017190 → TD-TC-017190.step1.return.json, TD-TC-017190.step2.void-return.json, TD-TC-017190.step3.void-return.json<br>TC-017191 → TD-TC-017191.step1.return.json, TD-TC-017191.step2.void-return.json, TD-TC-017191.step3.totals.json<br>TC-017192 → TD-TC-017192.step1.return.json, TD-TC-017192.step2.totals.json<br>TC-017195 → TD-TC-017195.json<br>TC-017196 → TD-TC-017196.step1.return.json, TD-TC-017196.step2.void-return.json<br>TC-017197 → TD-TC-017197.step1.return.json, TD-TC-017197.step2.void-return.json<br>TC-017198 → TD-TC-017198.step1.return.json, TD-TC-017198.step2.void-return.json<br>TC-017199 → TD-TC-017199.step1.return.json, TD-TC-017199.step2.void-return.json, TD-TC-017199.step3.void-return.json<br>TC-017200 → TD-TC-017200.step1.return.json, TD-TC-017200.step2.void-return.json, TD-TC-017200.step3.totals.json<br>TC-017201 → TD-TC-017201.step1.return.json, TD-TC-017201.step2.totals.json<br>TC-017204 → TD-TC-017204.json<br>TC-017205 → TD-TC-017205.step1.balance-inquiry.json, TD-TC-017205.step2.totals.json<br>TC-017208 → TD-TC-017208.json<br>TC-017209 → TD-TC-017209.step1.balance-inquiry.json, TD-TC-017209.step2.totals.json<br>TC-017212 → TD-TC-017212.json<br>TC-017213 → TD-TC-017213.step1.balance-inquiry.json, TD-TC-017213.step2.totals.json<br>TC-017216 → TD-TC-017216.json<br>TC-017217 → TD-TC-017217.step1.balance-inquiry.json, TD-TC-017217.step2.totals.json<br>TC-017220 → TD-TC-017220.json<br>TC-017221 → TD-TC-017221.step1.balance-inquiry.json, TD-TC-017221.step2.totals.json<br>TC-017245 → TD-TC-017245.step1.purchase.json, TD-TC-017245.step2.reversal.json, TD-TC-017245.step3.reversal.json<br>TC-017248 → TD-TC-017248.step1.purchase.json, TD-TC-017248.step2.reversal.json, TD-TC-017248.step3.reversal.json<br>TC-017251 → TD-TC-017251.step1.purchase.json, TD-TC-017251.step2.reversal.json, TD-TC-017251.step3.reversal.json<br>TC-017254 → TD-TC-017254.step1.purchase.json, TD-TC-017254.step2.reversal.json, TD-TC-017254.step3.reversal.json<br>TC-017257 → TD-TC-017257.step1.purchase.json, TD-TC-017257.step2.reversal.json, TD-TC-017257.step3.reversal.json<br>TC-017269 → TD-TC-017269.json<br>TC-017270 → TD-TC-017270.json<br>TC-017271 → TD-TC-017271.json<br>TC-017272 → TD-TC-017272.json<br>TC-017273 → TD-TC-017273.json<br>TC-017275 → TD-TC-017275.step1.purchase.json, TD-TC-017275.step2.timeout-reversal.json<br>TC-017276 → TD-TC-017276.step1.purchase.json, TD-TC-017276.step2.timeout-reversal.json, TD-TC-017276.step3.timeout-reversal.json<br>TC-017280 → TD-TC-017280.step1.purchase.json, TD-TC-017280.step2.timeout-reversal.json<br>TC-017281 → TD-TC-017281.step1.purchase.json, TD-TC-017281.step2.timeout-reversal.json, TD-TC-017281.step3.timeout-reversal.json<br>TC-017285 → TD-TC-017285.step1.purchase.json, TD-TC-017285.step2.timeout-reversal.json<br>TC-017286 → TD-TC-017286.step1.purchase.json, TD-TC-017286.step2.timeout-reversal.json, TD-TC-017286.step3.timeout-reversal.json<br>TC-017289 → TD-TC-017289.step1.auth-only.json, TD-TC-017289.step2.cancellation.json<br>TC-017292 → TD-TC-017292.step1.auth-only.json, TD-TC-017292.step2.cancellation.json<br>TC-017294 → TD-TC-017294.step1.auth-only.json, TD-TC-017294.step2.completion.json, TD-TC-017294.step3.timeout-reversal.json<br>TC-017297 → TD-TC-017297.step1.auth-only.json, TD-TC-017297.step2.cancellation.json<br>TC-017299 → TD-TC-017299.step1.auth-only.json, TD-TC-017299.step2.cancellation.json, TD-TC-017299.step3.cancellation.json<br>TC-017302 → TD-TC-017302.step1.auth-only.json, TD-TC-017302.step2.cancellation.json<br>TC-017304 → TD-TC-017304.step1.auth-only.json, TD-TC-017304.step2.completion.json, TD-TC-017304.step3.timeout-reversal.json<br>TC-017307 → TD-TC-017307.step1.auth-only.json, TD-TC-017307.step2.cancellation.json<br>TC-017309 → TD-TC-017309.step1.auth-only.json, TD-TC-017309.step2.cancellation.json, TD-TC-017309.step3.cancellation.json<br>TC-017312 → TD-TC-017312.step1.auth-only.json, TD-TC-017312.step2.cancellation.json<br>TC-017314 → TD-TC-017314.step1.auth-only.json, TD-TC-017314.step2.completion.json, TD-TC-017314.step3.timeout-reversal.json<br>TC-017317 → TD-TC-017317.step1.auth-only.json, TD-TC-017317.step2.cancellation.json<br>TC-017319 → TD-TC-017319.step1.auth-only.json, TD-TC-017319.step2.cancellation.json, TD-TC-017319.step3.cancellation.json<br>TC-017322 → TD-TC-017322.step1.purchase.json, TD-TC-017322.step2.timeout-reversal.json<br>TC-017323 → TD-TC-017323.step1.purchase.json, TD-TC-017323.step2.timeout-reversal.json, TD-TC-017323.step3.timeout-reversal.json<br>TC-017327 → TD-TC-017327.step1.purchase.json, TD-TC-017327.step2.timeout-reversal.json<br>TC-017328 → TD-TC-017328.step1.purchase.json, TD-TC-017328.step2.timeout-reversal.json, TD-TC-017328.step3.timeout-reversal.json<br>TC-017332 → TD-TC-017332.step1.purchase.json, TD-TC-017332.step2.timeout-reversal.json<br>TC-017333 → TD-TC-017333.step1.purchase.json, TD-TC-017333.step2.timeout-reversal.json, TD-TC-017333.step3.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-016817.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016841** (BR14_TS1_TC19)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-016841.step1.purchase.json`, `TD-TC-016841.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016841.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532924497330594`**<br>• **Card Discretionary Block Data** = **`0432`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168411`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016841.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5532924497330594`**<br>• **Card Discretionary Block Data** = **`0432`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168411`**<br>• **Approval Number** = **`GAS766`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 19](<../../../../30_11_11_full_run/moneris_canada_credit/test_cases/test_cases.jsonl#L19>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-016843 → TD-TC-016843.step1.purchase.json, TD-TC-016843.step2.void.json<br>TC-016844 → TD-TC-016844.step1.purchase.json, TD-TC-016844.step2.split-tender.json<br>TC-016848 → TD-TC-016848.step1.purchase.json, TD-TC-016848.step2.timeout-reversal.json<br>TC-016883 → TD-TC-016883.step1.purchase.json, TD-TC-016883.step2.void.json<br>TC-016884 → TD-TC-016884.step1.purchase.json, TD-TC-016884.step2.split-tender.json<br>TC-016888 → TD-TC-016888.step1.purchase.json, TD-TC-016888.step2.timeout-reversal.json<br>TC-016923 → TD-TC-016923.step1.purchase.json, TD-TC-016923.step2.void.json<br>TC-016924 → TD-TC-016924.step1.purchase.json, TD-TC-016924.step2.split-tender.json<br>TC-016928 → TD-TC-016928.step1.purchase.json, TD-TC-016928.step2.timeout-reversal.json<br>TC-016962 → TD-TC-016962.step1.purchase.json, TD-TC-016962.step2.void.json<br>TC-016963 → TD-TC-016963.step1.purchase.json, TD-TC-016963.step2.split-tender.json<br>TC-016967 → TD-TC-016967.step1.purchase.json, TD-TC-016967.step2.timeout-reversal.json<br>TC-017001 → TD-TC-017001.step1.purchase.json, TD-TC-017001.step2.void.json<br>TC-017002 → TD-TC-017002.step1.purchase.json, TD-TC-017002.step2.split-tender.json<br>TC-017006 → TD-TC-017006.step1.purchase.json, TD-TC-017006.step2.timeout-reversal.json<br>TC-017045 → TD-TC-017045.step1.auth-only.json, TD-TC-017045.step2.cancellation.json<br>TC-017046 → TD-TC-017046.step1.auth-only.json, TD-TC-017046.step2.split-tender.json<br>TC-017066 → TD-TC-017066.step1.auth-only.json, TD-TC-017066.step2.cancellation.json<br>TC-017067 → TD-TC-017067.step1.auth-only.json, TD-TC-017067.step2.split-tender.json<br>TC-017087 → TD-TC-017087.step1.auth-only.json, TD-TC-017087.step2.cancellation.json<br>TC-017088 → TD-TC-017088.step1.auth-only.json, TD-TC-017088.step2.split-tender.json<br>TC-017108 → TD-TC-017108.step1.auth-only.json, TD-TC-017108.step2.cancellation.json<br>TC-017109 → TD-TC-017109.step1.auth-only.json, TD-TC-017109.step2.split-tender.json<br>TC-017129 → TD-TC-017129.step1.auth-only.json, TD-TC-017129.step2.cancellation.json<br>TC-017130 → TD-TC-017130.step1.auth-only.json, TD-TC-017130.step2.split-tender.json<br>TC-017297 → TD-TC-017297.step1.auth-only.json, TD-TC-017297.step2.cancellation.json<br>TC-017298 → TD-TC-017298.step1.auth-only.json, TD-TC-017298.step2.split-tender.json<br>TC-017307 → TD-TC-017307.step1.auth-only.json, TD-TC-017307.step2.cancellation.json<br>TC-017308 → TD-TC-017308.step1.auth-only.json, TD-TC-017308.step2.split-tender.json<br>TC-017317 → TD-TC-017317.step1.auth-only.json, TD-TC-017317.step2.cancellation.json<br>TC-017318 → TD-TC-017318.step1.auth-only.json, TD-TC-017318.step2.split-tender.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The quote cited for p.87 comes from an unrelated section (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.85** (printed 10-8), Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service): "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=85>)<br>
**ATL105 2026-3, PDF p.82** (printed 10-5), Section 10.1.2.1 Partial Approval Transaction: "Approved Amount (Element No. 6) contains the approved partial amount, and the POS device must prompt for payment of the remaining balance due on the sale." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=82>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016843** (BR14_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partially approved → Purchase Reversal for the approved amount<br>**File:** `TD-TC-016843.step1.purchase.json`, `TD-TC-016843.step2.void.json`, status `needs_client_input`<br><br>**Step 1 file: `TD-TC-016843.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5532784631262933`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**Step 2 file: `TD-TC-016843.step2.void.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`077`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `020`<br>• **Account Number** = **`5532784631262933`**<br>• **Card Discretionary Block Data** = **`0927`**<br>• **Nonfuel Amount** = **`750`**<br>• **Sequence Number** = **`168431`**<br>• **Approval Number** = **`PT9Q5E`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• **Moneris Data Segment (Request) (Segment 135)**, Length **`?`**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**The question.** The quote is word-for-word, but it comes from Section 10.1.6.1.3 Split Tender Processing (part of 10.1.6 Healthcare Auto-Substantiation Service), PDF p.87 (printed 10-8); that section is about FSA/HRA healthcare benefit cards. ⚠️<br>• **Actual** = `spec_basis[1]` = p.87: "A Split Tender transaction results when a Partial Approval is returned to the POS in the transaction response." ⚠️<br>• **Expected** = Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Corrected version.** Cite Section 10.1.2.1 Partial Approval Transaction, PDF p.84 (printed 10-5) as the main basis for a normal MasterCard credit card.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 21](<../../../../30_11_11_full_run/moneris_canada_credit/test_cases/test_cases.jsonl#L21>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-016818 → TD-TC-016818.json<br>TC-016826 → TD-TC-016826.json<br>TC-016836 → TD-TC-016836.json<br>TC-016859 → TD-TC-016859.json<br>TC-016867 → TD-TC-016867.json<br>TC-016877 → TD-TC-016877.json<br>TC-016898 → TD-TC-016898.json<br>TC-016906 → TD-TC-016906.json<br>TC-016916 → TD-TC-016916.json<br>TC-016938 → TD-TC-016938.json<br>TC-016946 → TD-TC-016946.json<br>TC-016956 → TD-TC-016956.json<br>TC-016977 → TD-TC-016977.json<br>TC-016985 → TD-TC-016985.json<br>TC-016995 → TD-TC-016995.json<br>TC-017336 → TD-TC-017336.json<br>TC-017337 → TD-TC-017337.json<br>TC-017338 → TD-TC-017338.json<br>TC-017339 → TD-TC-017339.json<br>TC-017340 → TD-TC-017340.json<br>TC-017341 → TD-TC-017341.json<br>TC-017342 → TD-TC-017342.json<br>TC-017344 → TD-TC-017344.json<br>TC-017346 → TD-TC-017346.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016818** (BR14_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-016818.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 135). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560936746036165`**<br>• **Card Discretionary Block Data** = **`0627`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`168181`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 4: Moneris Data Segment (Request) (Segment 135), Length `?`.**<br>• **Segment Length Indicator** = **`012`**<br>• **Moneris Data** = **`001`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[11]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/moneris_canada_credit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[11]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-017336`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-017336.json: Partial Approval Indicator omission test on a magstripe Balance Inquiry with entry mode 02 (precedent D-09 entry mode 02 vs 90 on magstripe negatives: NEEDS_SME)<br><br>**Action:** entry mode 90 for magstripe<br><br>**Recorded review:** `18840ddc`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017336** (BR14_TS18_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Partial Approval Indicator omitted → declined"*<br>**Goal:** Required field Partial Approval Indicator omitted<br>**File:** `TD-TC-017336.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `Seg 111 Table 005`<br><br>**Step 2: What the test data sends / setup.** `021 (entry mode 02) on magnetic stripe negative` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-017336.json: Partial Approval Indicator omission test on a magstripe Balance Inquiry with entry mode 02 (precedent D-09 entry mode 02 vs 90 on magstripe negatives: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** entry mode 90 for magstripe

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-016817`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TD-TC-016817.step1.purchase.json; expiry-only data on a stripe read (precedent D-13: NEEDS_SME)<br><br>**Action:** track 2 data<br><br>**Recorded review:** `e4e8da5d`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `step 1 Seg 100 → Card Discretionary Block Data`<br><br>**Step 2: What the test data sends / setup.** `0629 on magnetic stripe (Table 005 = 901)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TD-TC-016817.step1.purchase.json; expiry-only data on a stripe read (precedent D-13: NEEDS_SME) ⚠️<br><br>**Step 4: Action.** track 2 data

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-017142`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C8 (30-11): opened TD-TC-017142 steps 1-2; the TC itself flags the completion code as an SME question, no rule decides it (S-xx precedent)<br><br>**Action:** BUYPASS to confirm TT 6 or 0<br><br>**Recorded review:** `ad09fdb5`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017142** (BR14_TS12_TC5)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Authorization Only → Mail/Phone Purchase with Sequence Number not matching the original → declined<br>**File:** `TD-TC-017142.step1.moto-auth-only.json`, `TD-TC-017142.step2.completion.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `6020 (completion of Mail/Phone Auth Only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-017142 steps 1-2; the TC itself flags the completion code as an SME question, no rule decides it (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm TT 6 or 0

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-016817`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C9 (30-11): opened TC-016817 and its test data; several acceptable codes without stated host setup (precedent C-04)<br><br>**Action:** one expected Response Code<br><br>**Recorded review:** `83f11bae`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016817** (BR14_TS1_TC1)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved"*<br>**Goal:** Happy path: Purchase/Capture (returns Universal Unique Identifier) → Purchase Reversal sending Table 029 Universal Unique Identifier<br>**File:** `TD-TC-016817.step1.purchase.json`, `TD-TC-016817.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `expected_response.response_code step 2`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-016817 and its test data; several acceptable codes without stated host setup (precedent C-04) ⚠️<br><br>**Step 4: Action.** one expected Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-016844`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C10 (30-11): opened TC-016844 and TD-TC-016844 step 1: needs a partial-approval card/simulator trigger from the client (S-xx precedent)<br><br>**Action:** client partial-approval test card<br><br>**Recorded review:** `b3cb94e4`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016844** (BR14_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partly paid → remaining balance on a second card (split payment)<br>**File:** `TD-TC-016844.step1.purchase.json`, `TD-TC-016844.step2.split-tender.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `step 1 expected Response Code`<br><br>**Step 2: What the test data sends / setup.** `F (partial approval)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened TC-016844 and TD-TC-016844 step 1: needs a partial-approval card/simulator trigger from the client (S-xx precedent) ⚠️<br><br>**Step 4: Action.** client partial-approval test card

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-017050`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C11 (30-11): opened TD-TC-017050.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent)<br><br>**Action:** BUYPASS to confirm<br><br>**Recorded review:** `5b21368f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017050** (BR14_TS7_TC21)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-017050.step1.auth-only.json`, `TD-TC-017050.step2.completion.json`, `TD-TC-017050.step3.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 AO bucket`<br><br>**Step 2: What the test data sends / setup.** `only CC bucket after Auth Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C11 (30-11): opened TD-TC-017050.step3.totals.json; no rule says whether a completed Auth Only keeps an AO bucket (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-017164`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C12 (30-11): opened TD-TC-017164 steps 1-2; ATL105 defines no sign for a negative totals amount (S-xx precedent)<br><br>**Action:** BUYPASS to confirm sign<br><br>**Recorded review:** `c8fa10e7`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017164** (BR14_TS13_TC7)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-017164.step1.return.json`, `TD-TC-017164.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 Totals`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000 after Merchandise Return 1500` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C12 (30-11): opened TD-TC-017164 steps 1-2; ATL105 defines no sign for a negative totals amount (S-xx precedent) ⚠️<br><br>**Step 4: Action.** BUYPASS to confirm sign

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**29 TCs** (Main)<br>TC-016835 → TD-TC-016835.step1.purchase.json, TD-TC-016835.step2.timeout-reversal.json<br>TC-016874 → TD-TC-016874.step1.purchase.json, TD-TC-016874.step2.reversal.json<br>TC-016876 → TD-TC-016876.step1.purchase.json, TD-TC-016876.step2.timeout-reversal.json<br>TC-016913 → TD-TC-016913.step1.purchase.json, TD-TC-016913.step2.reversal.json<br>TC-016915 → TD-TC-016915.step1.purchase.json, TD-TC-016915.step2.timeout-reversal.json<br>TC-016953 → TD-TC-016953.step1.purchase.json, TD-TC-016953.step2.reversal.json<br>TC-016955 → TD-TC-016955.step1.purchase.json, TD-TC-016955.step2.timeout-reversal.json<br>TC-016992 → TD-TC-016992.step1.purchase.json, TD-TC-016992.step2.reversal.json<br>TC-016994 → TD-TC-016994.step1.purchase.json, TD-TC-016994.step2.timeout-reversal.json<br>TC-017019 → TD-TC-017019.step1.moto-purchase.json, TD-TC-017019.step2.moto-reversal.json<br>TC-017021 → TD-TC-017021.step1.moto-purchase.json, TD-TC-017021.step2.timeout-reversal.json<br>TC-017036 → TD-TC-017036.step1.auth-only.json, TD-TC-017036.step2.cancellation.json<br>TC-017038 → TD-TC-017038.step1.auth-only.json, TD-TC-017038.step2.completion.json<br>TC-017057 → TD-TC-017057.step1.auth-only.json, TD-TC-017057.step2.cancellation.json<br>TC-017059 → TD-TC-017059.step1.auth-only.json, TD-TC-017059.step2.completion.json<br>TC-017078 → TD-TC-017078.step1.auth-only.json, TD-TC-017078.step2.cancellation.json<br>TC-017080 → TD-TC-017080.step1.auth-only.json, TD-TC-017080.step2.completion.json<br>TC-017099 → TD-TC-017099.step1.auth-only.json, TD-TC-017099.step2.cancellation.json<br>TC-017101 → TD-TC-017101.step1.auth-only.json, TD-TC-017101.step2.completion.json<br>TC-017120 → TD-TC-017120.step1.auth-only.json, TD-TC-017120.step2.cancellation.json<br>TC-017122 → TD-TC-017122.step1.auth-only.json, TD-TC-017122.step2.completion.json<br>TC-017141 → TD-TC-017141.step1.moto-auth-only.json, TD-TC-017141.step2.cancellation.json<br>TC-017143 → TD-TC-017143.step1.moto-auth-only.json, TD-TC-017143.step2.completion.json<br>TC-017160 → TD-TC-017160.step1.return.json, TD-TC-017160.step2.void-return.json<br>TC-017170 → TD-TC-017170.step1.return.json, TD-TC-017170.step2.void-return.json<br>TC-017179 → TD-TC-017179.step1.return.json, TD-TC-017179.step2.void-return.json<br>TC-017188 → TD-TC-017188.step1.return.json, TD-TC-017188.step2.void-return.json<br>TC-017197 → TD-TC-017197.step1.return.json, TD-TC-017197.step2.void-return.json<br>TC-017341 → TD-TC-017341.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016835** (BR14_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-016835.step1.purchase.json`, `TD-TC-016835.step2.timeout-reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `TD-TC-016835.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-016844`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Test data does not meet a rule check written in its own test case.**<br><br>Worklist main C5 (30-11): opened TD-TC-016844 steps 1-2 and sidecars: both Account Numbers are declared awaiting_client_value stand-ins (open item: client supplies card A and card B); the check only compares a stand-in with the original step, an awaited item (G-06)<br><br>**Conclusion:** card B differs from card A (client to supply)<br><br>**Recorded review:** `3d3c3523`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016844** (BR14_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved"*<br>**Goal:** Valid flow: Purchase/Capture partly paid → remaining balance on a second card (split payment)<br>**File:** `TD-TC-016844.step1.purchase.json`, `TD-TC-016844.step2.split-tender.json`, status `blocked_verification`<br><br>**Step 1: What the TC carries.** `Seg 100 → AccountNumber step 2 vs step 1`<br><br>**Step 2: What the test data sends / setup.** `5533053771255365 in both steps` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-016844 steps 1-2 and sidecars: both Account Numbers are declared awaiting_client_value stand-ins (open item: client supplies card A and card B); the check only compares a stand-in with the original step, an awaited item (G-06)<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** card B differs from card A (client to supply)

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-017051`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C6 (30-11): opened TD-TC-017051 steps 1-2 and `element 13`: after an approved Authorization Only, AO is a valid Card Label and is kept out of the grand total, which matches the file<br><br>**Conclusion:** validator expects CC<br><br>**Recorded review:** `8ba9d560`; **REJECTED**; confidence `high`; rules read: ELEM-A-RULE-039<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-017051** (BR14_TS7_TC22)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only approved → Totals Request<br>**File:** `TD-TC-017051.step1.auth-only.json`, `TD-TC-017051.step2.totals.json`, status `requires_review`<br><br>**Step 1: What the TC carries.** `Seg 105 → Card Label`<br><br>**Step 2: What the test data sends / setup.** `'AO  ' count 00001 amount 00001500, grand total 00000000` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TD-TC-017051 steps 1-2 and `element 13`: after an approved Authorization Only, AO is a valid Card Label and is kept out of the grand total, which matches the file<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator expects CC

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-016833`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C7 (30-11): opened TD-TC-016833 steps 1-2: generated 'different terminal' is an environment value; part D decision [ba_dev_filter] C-07 says not a test data defect<br><br>**Conclusion:** second real terminal (environment value)<br><br>**Recorded review:** `df354067`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/moneris_canada_credit/Moneris_(Canada)_Credit_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-016833** (BR14_TS1_TC13)<br>**Name:** *"BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-016833.step1.purchase.json`, `TD-TC-016833.step2.reversal.json`, status `needs_client_input`<br><br>**Step 1: What the TC carries.** `step 2 Seg 100 → Terminal Identifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TD-TC-016833 steps 1-2: generated 'different terminal' is an environment value; part D decision [ba_dev_filter] C-07 says not a test data defect<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** second real terminal (environment value)

</td>
</tr>
</tbody>
</table>
