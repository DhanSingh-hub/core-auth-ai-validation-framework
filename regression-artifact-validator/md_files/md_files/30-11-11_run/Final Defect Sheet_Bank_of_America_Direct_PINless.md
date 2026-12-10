# Run Set 30-11-2026: Defect Sheet (Bank of America Direct PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-0a5a4265d9`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `bank_of_america_direct_pinless_debit:main:20261130-221949-abb126` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 4 · FAIL 274 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md>) · easy-read: [Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md>)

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

1-7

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

8-10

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

11-25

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

26-27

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

§ Main: all 10 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-10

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-25

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

26-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 3 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `bank_of_america_direct_pinless_debit@20261130-221949-abb126`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**64 TCs** (Main)<br>TC-030951 → TD-TC-030951.step1.purchase.json, TD-TC-030951.step2.timeout-reversal.json<br>TC-030952 → TD-TC-030952.step1.purchase.json, TD-TC-030952.step2.timeout-reversal.json<br>TC-030956 → TD-TC-030956.step1.purchase.json, TD-TC-030956.step2.timeout-reversal.json<br>TC-030957 → TD-TC-030957.step1.purchase.json, TD-TC-030957.step2.timeout-reversal.json, TD-TC-030957.step3.timeout-reversal.json<br>TC-030958 → TD-TC-030958.step1.purchase.json, TD-TC-030958.step2.timeout-reversal.json<br>TC-030959 → TD-TC-030959.step1.purchase.json, TD-TC-030959.step2.timeout-reversal.json<br>TC-030960 → TD-TC-030960.step1.purchase.json, TD-TC-030960.step2.timeout-reversal.json<br>TC-030961 → TD-TC-030961.step1.purchase.json, TD-TC-030961.step2.timeout-reversal.json, TD-TC-030961.step3.timeout-reversal.json, TD-TC-030961.step4.timeout-reversal.json<br>TC-030983 → TD-TC-030983.step1.purchase.json, TD-TC-030983.step2.timeout-reversal.json<br>TC-030984 → TD-TC-030984.step1.purchase.json, TD-TC-030984.step2.timeout-reversal.json<br>TC-030989 → TD-TC-030989.step1.purchase.json, TD-TC-030989.step2.timeout-reversal.json<br>TC-030990 → TD-TC-030990.step1.purchase.json, TD-TC-030990.step2.timeout-reversal.json, TD-TC-030990.step3.timeout-reversal.json<br>TC-030991 → TD-TC-030991.step1.purchase.json, TD-TC-030991.step2.timeout-reversal.json<br>TC-030992 → TD-TC-030992.step1.purchase.json, TD-TC-030992.step2.timeout-reversal.json<br>TC-030993 → TD-TC-030993.step1.purchase.json, TD-TC-030993.step2.timeout-reversal.json<br>TC-030994 → TD-TC-030994.step1.purchase.json, TD-TC-030994.step2.timeout-reversal.json, TD-TC-030994.step3.timeout-reversal.json, TD-TC-030994.step4.timeout-reversal.json<br>TC-031013 → TD-TC-031013.step1.purchase.json, TD-TC-031013.step2.timeout-reversal.json<br>TC-031014 → TD-TC-031014.step1.purchase.json, TD-TC-031014.step2.timeout-reversal.json<br>TC-031018 → TD-TC-031018.step1.purchase.json, TD-TC-031018.step2.timeout-reversal.json<br>TC-031019 → TD-TC-031019.step1.purchase.json, TD-TC-031019.step2.timeout-reversal.json, TD-TC-031019.step3.timeout-reversal.json<br>TC-031020 → TD-TC-031020.step1.purchase.json, TD-TC-031020.step2.timeout-reversal.json<br>TC-031021 → TD-TC-031021.step1.purchase.json, TD-TC-031021.step2.timeout-reversal.json<br>TC-031022 → TD-TC-031022.step1.purchase.json, TD-TC-031022.step2.timeout-reversal.json<br>TC-031023 → TD-TC-031023.step1.purchase.json, TD-TC-031023.step2.timeout-reversal.json, TD-TC-031023.step3.timeout-reversal.json, TD-TC-031023.step4.timeout-reversal.json<br>TC-031050 → TD-TC-031050.step1.purchase.json, TD-TC-031050.step2.timeout-reversal.json<br>TC-031051 → TD-TC-031051.step1.purchase.json, TD-TC-031051.step2.timeout-reversal.json<br>TC-031055 → TD-TC-031055.step1.purchase.json, TD-TC-031055.step2.timeout-reversal.json<br>TC-031056 → TD-TC-031056.step1.purchase.json, TD-TC-031056.step2.timeout-reversal.json, TD-TC-031056.step3.timeout-reversal.json<br>TC-031057 → TD-TC-031057.step1.purchase.json, TD-TC-031057.step2.timeout-reversal.json<br>TC-031058 → TD-TC-031058.step1.purchase.json, TD-TC-031058.step2.timeout-reversal.json<br>TC-031059 → TD-TC-031059.step1.purchase.json, TD-TC-031059.step2.timeout-reversal.json<br>TC-031060 → TD-TC-031060.step1.purchase.json, TD-TC-031060.step2.timeout-reversal.json, TD-TC-031060.step3.timeout-reversal.json, TD-TC-031060.step4.timeout-reversal.json<br>TC-031078 → TD-TC-031078.step1.purchase.json, TD-TC-031078.step2.timeout-reversal.json<br>TC-031079 → TD-TC-031079.step1.purchase.json, TD-TC-031079.step2.timeout-reversal.json<br>TC-031083 → TD-TC-031083.step1.purchase.json, TD-TC-031083.step2.timeout-reversal.json<br>TC-031084 → TD-TC-031084.step1.purchase.json, TD-TC-031084.step2.timeout-reversal.json, TD-TC-031084.step3.timeout-reversal.json<br>TC-031085 → TD-TC-031085.step1.purchase.json, TD-TC-031085.step2.timeout-reversal.json<br>TC-031086 → TD-TC-031086.step1.purchase.json, TD-TC-031086.step2.timeout-reversal.json<br>TC-031087 → TD-TC-031087.step1.purchase.json, TD-TC-031087.step2.timeout-reversal.json<br>TC-031088 → TD-TC-031088.step1.purchase.json, TD-TC-031088.step2.timeout-reversal.json, TD-TC-031088.step3.timeout-reversal.json, TD-TC-031088.step4.timeout-reversal.json<br>TC-031106 → TD-TC-031106.step1.purchase.json, TD-TC-031106.step2.timeout-reversal.json<br>TC-031107 → TD-TC-031107.step1.purchase.json, TD-TC-031107.step2.timeout-reversal.json<br>TC-031111 → TD-TC-031111.step1.purchase.json, TD-TC-031111.step2.timeout-reversal.json<br>TC-031112 → TD-TC-031112.step1.purchase.json, TD-TC-031112.step2.timeout-reversal.json, TD-TC-031112.step3.timeout-reversal.json<br>TC-031113 → TD-TC-031113.step1.purchase.json, TD-TC-031113.step2.timeout-reversal.json<br>TC-031114 → TD-TC-031114.step1.purchase.json, TD-TC-031114.step2.timeout-reversal.json<br>TC-031115 → TD-TC-031115.step1.purchase.json, TD-TC-031115.step2.timeout-reversal.json<br>TC-031116 → TD-TC-031116.step1.purchase.json, TD-TC-031116.step2.timeout-reversal.json, TD-TC-031116.step3.timeout-reversal.json, TD-TC-031116.step4.timeout-reversal.json<br>TC-031134 → TD-TC-031134.step1.purchase.json, TD-TC-031134.step2.timeout-reversal.json<br>TC-031135 → TD-TC-031135.step1.purchase.json, TD-TC-031135.step2.timeout-reversal.json<br>TC-031138 → TD-TC-031138.step1.purchase.json, TD-TC-031138.step2.timeout-reversal.json<br>TC-031139 → TD-TC-031139.step1.purchase.json, TD-TC-031139.step2.timeout-reversal.json, TD-TC-031139.step3.timeout-reversal.json<br>TC-031140 → TD-TC-031140.step1.purchase.json, TD-TC-031140.step2.timeout-reversal.json<br>TC-031141 → TD-TC-031141.step1.purchase.json, TD-TC-031141.step2.timeout-reversal.json<br>TC-031142 → TD-TC-031142.step1.purchase.json, TD-TC-031142.step2.timeout-reversal.json<br>TC-031143 → TD-TC-031143.step1.purchase.json, TD-TC-031143.step2.timeout-reversal.json, TD-TC-031143.step3.timeout-reversal.json, TD-TC-031143.step4.timeout-reversal.json<br>TC-031162 → TD-TC-031162.step1.purchase.json, TD-TC-031162.step2.timeout-reversal.json<br>TC-031163 → TD-TC-031163.step1.purchase.json, TD-TC-031163.step2.timeout-reversal.json<br>TC-031167 → TD-TC-031167.step1.purchase.json, TD-TC-031167.step2.timeout-reversal.json<br>TC-031168 → TD-TC-031168.step1.purchase.json, TD-TC-031168.step2.timeout-reversal.json, TD-TC-031168.step3.timeout-reversal.json<br>TC-031169 → TD-TC-031169.step1.purchase.json, TD-TC-031169.step2.timeout-reversal.json<br>TC-031170 → TD-TC-031170.step1.purchase.json, TD-TC-031170.step2.timeout-reversal.json<br>TC-031171 → TD-TC-031171.step1.purchase.json, TD-TC-031171.step2.timeout-reversal.json<br>TC-031172 → TD-TC-031172.step1.purchase.json, TD-TC-031172.step2.timeout-reversal.json, TD-TC-031172.step3.timeout-reversal.json, TD-TC-031172.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0932' (September 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3209'; the file repeats '0932', which read as YYMM is month '32' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** expiry as YYMM in the follow-on (3209)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030951** (BR47_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030951.step1.purchase.json`, `TD-TC-030951.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030951.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560997236688600`**<br>• **Card Discretionary Block Data** = **`0932`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309511`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-030951.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560997236688600`**<br>• **Card Discretionary Block Data** = **`0932`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0932' (September 2032). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3209'; the file repeats '0932', which read as YYMM is month '32' - not a valid month. ❌<br>• **Actual** = `0932` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3209` - the expiry as YYMM (the original's MMYY `0932` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** expiry as YYMM in the follow-on (3209)<br><br>**Check by hand:** step 2, [TD-TC-030951.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-030951.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-031000 → TD-TC-031000.json<br>TC-031028 → TD-TC-031028.json<br>TC-031033 → TD-TC-031033.json<br>TC-031035 → TD-TC-031035.json<br>TC-031037 → TD-TC-031037.json<br>TC-031065 → TD-TC-031065.json<br>TC-031093 → TD-TC-031093.json<br>TC-031121 → TD-TC-031121.json<br>TC-031148 → TD-TC-031148.json<br>TC-031177 → TD-TC-031177.json<br>TC-031182 → TD-TC-031182.json<br>TC-031186 → TD-TC-031186.json<br>TC-031189 → TD-TC-031189.json<br>TC-031192 → TD-TC-031192.json<br>TC-031195 → TD-TC-031195.json<br>TC-031198 → TD-TC-031198.json<br>TC-031201 → TD-TC-031201.json<br>TC-031204 → TD-TC-031204.json<br>TC-031244 → TD-TC-031244.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030969.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031000** (BR47_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-031000.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5115336566216809`**<br>• **Card Discretionary Block Data** = **`300320101194456`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`310001`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-031000.json line 10](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-031000.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-031134 → TD-TC-031134.step1.purchase.json, TD-TC-031134.step2.timeout-reversal.json<br>TC-031135 → TD-TC-031135.step1.purchase.json, TD-TC-031135.step2.timeout-reversal.json<br>TC-031139 → TD-TC-031139.step1.purchase.json, TD-TC-031139.step2.timeout-reversal.json, TD-TC-031139.step3.timeout-reversal.json<br>TC-031140 → TD-TC-031140.step1.purchase.json, TD-TC-031140.step2.timeout-reversal.json<br>TC-031148 → TD-TC-031148.json<br>TC-031201 → TD-TC-031201.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031134** (BR47_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-031134.step1.purchase.json`, `TD-TC-031134.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-031134.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5569828379350099`**<br>• **Card Discretionary Block Data** = **`1131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`311341`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-031134.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5569828379350099`**<br>• **Card Discretionary Block Data** = **`1131`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-031134.step1.purchase.json line 27](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-031134.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-030952 → TD-TC-030952.step1.purchase.json, TD-TC-030952.step2.timeout-reversal.json<br>TC-030956 → TD-TC-030956.step1.purchase.json, TD-TC-030956.step2.timeout-reversal.json<br>TC-030957 → TD-TC-030957.step1.purchase.json, TD-TC-030957.step2.timeout-reversal.json, TD-TC-030957.step3.timeout-reversal.json<br>TC-030958 → TD-TC-030958.step1.purchase.json, TD-TC-030958.step2.timeout-reversal.json<br>TC-030959 → TD-TC-030959.step1.purchase.json, TD-TC-030959.step2.timeout-reversal.json<br>TC-030960 → TD-TC-030960.step1.purchase.json, TD-TC-030960.step2.timeout-reversal.json<br>TC-030961 → TD-TC-030961.step1.purchase.json, TD-TC-030961.step2.timeout-reversal.json, TD-TC-030961.step3.timeout-reversal.json, TD-TC-030961.step4.timeout-reversal.json<br>TC-030962 → TD-TC-030962.step1.purchase.json, TD-TC-030962.step2.totals.json<br>TC-030983 → TD-TC-030983.step1.purchase.json, TD-TC-030983.step2.timeout-reversal.json<br>TC-030984 → TD-TC-030984.step1.purchase.json, TD-TC-030984.step2.timeout-reversal.json<br>TC-030989 → TD-TC-030989.step1.purchase.json, TD-TC-030989.step2.timeout-reversal.json<br>TC-030990 → TD-TC-030990.step1.purchase.json, TD-TC-030990.step2.timeout-reversal.json, TD-TC-030990.step3.timeout-reversal.json<br>TC-030991 → TD-TC-030991.step1.purchase.json, TD-TC-030991.step2.timeout-reversal.json<br>TC-030992 → TD-TC-030992.step1.purchase.json, TD-TC-030992.step2.timeout-reversal.json<br>TC-030993 → TD-TC-030993.step1.purchase.json, TD-TC-030993.step2.timeout-reversal.json<br>TC-030994 → TD-TC-030994.step1.purchase.json, TD-TC-030994.step2.timeout-reversal.json, TD-TC-030994.step3.timeout-reversal.json, TD-TC-030994.step4.timeout-reversal.json<br>TC-030995 → TD-TC-030995.step1.purchase.json, TD-TC-030995.step2.totals.json<br>TC-031013 → TD-TC-031013.step1.purchase.json, TD-TC-031013.step2.timeout-reversal.json<br>TC-031014 → TD-TC-031014.step1.purchase.json, TD-TC-031014.step2.timeout-reversal.json<br>TC-031018 → TD-TC-031018.step1.purchase.json, TD-TC-031018.step2.timeout-reversal.json<br>TC-031019 → TD-TC-031019.step1.purchase.json, TD-TC-031019.step2.timeout-reversal.json, TD-TC-031019.step3.timeout-reversal.json<br>TC-031020 → TD-TC-031020.step1.purchase.json, TD-TC-031020.step2.timeout-reversal.json<br>TC-031021 → TD-TC-031021.step1.purchase.json, TD-TC-031021.step2.timeout-reversal.json<br>TC-031022 → TD-TC-031022.step1.purchase.json, TD-TC-031022.step2.timeout-reversal.json<br>TC-031023 → TD-TC-031023.step1.purchase.json, TD-TC-031023.step2.timeout-reversal.json, TD-TC-031023.step3.timeout-reversal.json, TD-TC-031023.step4.timeout-reversal.json<br>TC-031024 → TD-TC-031024.step1.purchase.json, TD-TC-031024.step2.totals.json<br>TC-031050 → TD-TC-031050.step1.purchase.json, TD-TC-031050.step2.timeout-reversal.json<br>TC-031051 → TD-TC-031051.step1.purchase.json, TD-TC-031051.step2.timeout-reversal.json<br>TC-031055 → TD-TC-031055.step1.purchase.json, TD-TC-031055.step2.timeout-reversal.json<br>TC-031056 → TD-TC-031056.step1.purchase.json, TD-TC-031056.step2.timeout-reversal.json, TD-TC-031056.step3.timeout-reversal.json<br>TC-031057 → TD-TC-031057.step1.purchase.json, TD-TC-031057.step2.timeout-reversal.json<br>TC-031058 → TD-TC-031058.step1.purchase.json, TD-TC-031058.step2.timeout-reversal.json<br>TC-031059 → TD-TC-031059.step1.purchase.json, TD-TC-031059.step2.timeout-reversal.json<br>TC-031060 → TD-TC-031060.step1.purchase.json, TD-TC-031060.step2.timeout-reversal.json, TD-TC-031060.step3.timeout-reversal.json, TD-TC-031060.step4.timeout-reversal.json<br>TC-031061 → TD-TC-031061.step1.purchase.json, TD-TC-031061.step2.totals.json<br>TC-031162 → TD-TC-031162.step1.purchase.json, TD-TC-031162.step2.timeout-reversal.json<br>TC-031163 → TD-TC-031163.step1.purchase.json, TD-TC-031163.step2.timeout-reversal.json<br>TC-031167 → TD-TC-031167.step1.purchase.json, TD-TC-031167.step2.timeout-reversal.json<br>TC-031168 → TD-TC-031168.step1.purchase.json, TD-TC-031168.step2.timeout-reversal.json, TD-TC-031168.step3.timeout-reversal.json<br>TC-031169 → TD-TC-031169.step1.purchase.json, TD-TC-031169.step2.timeout-reversal.json<br>TC-031170 → TD-TC-031170.step1.purchase.json, TD-TC-031170.step2.timeout-reversal.json<br>TC-031171 → TD-TC-031171.step1.purchase.json, TD-TC-031171.step2.timeout-reversal.json<br>TC-031172 → TD-TC-031172.step1.purchase.json, TD-TC-031172.step2.timeout-reversal.json, TD-TC-031172.step3.timeout-reversal.json, TD-TC-031172.step4.timeout-reversal.json<br>TC-031173 → TD-TC-031173.step1.purchase.json, TD-TC-031173.step2.totals.json<br>TC-031180 → TD-TC-031180.step1.return.json, TD-TC-031180.step2.totals.json<br>TC-031184 → TD-TC-031184.step1.return.json, TD-TC-031184.step2.totals.json<br>TC-031188 → TD-TC-031188.step1.return.json, TD-TC-031188.step2.totals.json<br>TC-031191 → TD-TC-031191.step1.return.json, TD-TC-031191.step2.totals.json<br>TC-031203 → TD-TC-031203.step1.return.json, TD-TC-031203.step2.totals.json<br>TC-031235 → TD-TC-031235.json<br>TC-031236 → TD-TC-031236.json<br>TC-031237 → TD-TC-031237.json<br>TC-031240 → TD-TC-031240.json<br>TC-031241 → TD-TC-031241.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0128' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030951.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030952** (BR47_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030952.step1.purchase.json`, `TD-TC-030952.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030952.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5561810900351307`**<br>• **Card Discretionary Block Data** = **`0128`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309521`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-030952.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5561810900351307`**<br>• **Card Discretionary Block Data** = **`0128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309521`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0128' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0128` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-030952.step1.purchase.json line 15](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-030952.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**172 TCs** (Main)<br>TC-030940 → TD-TC-030940.json<br>TC-030941 → TD-TC-030941.json<br>TC-030942 → TD-TC-030942.json<br>TC-030943 → TD-TC-030943.json<br>TC-030944 → TD-TC-030944.json<br>TC-030945 → TD-TC-030945.json<br>TC-030946 → TD-TC-030946.json<br>TC-030947 → TD-TC-030947.json<br>TC-030948 → TD-TC-030948.json<br>TC-030949 → TD-TC-030949.json<br>TC-030950 → TD-TC-030950.json<br>TC-030953 → TD-TC-030953.json<br>TC-030954 → TD-TC-030954.json<br>TC-030955 → TD-TC-030955.json<br>TC-030963 → TD-TC-030963.json<br>TC-030964 → TD-TC-030964.json<br>TC-030965 → TD-TC-030965.json<br>TC-030966 → TD-TC-030966.json<br>TC-030967 → TD-TC-030967.json<br>TC-030968 → TD-TC-030968.json<br>TC-030970 → TD-TC-030970.json<br>TC-030971 → TD-TC-030971.json<br>TC-030972 → TD-TC-030972.json<br>TC-030973 → TD-TC-030973.json<br>TC-030974 → TD-TC-030974.json<br>TC-030975 → TD-TC-030975.json<br>TC-030976 → TD-TC-030976.json<br>TC-030977 → TD-TC-030977.json<br>TC-030978 → TD-TC-030978.json<br>TC-030979 → TD-TC-030979.json<br>TC-030980 → TD-TC-030980.json<br>TC-030981 → TD-TC-030981.json<br>TC-030982 → TD-TC-030982.json<br>TC-030985 → TD-TC-030985.json<br>TC-030986 → TD-TC-030986.json<br>TC-030987 → TD-TC-030987.json<br>TC-030988 → TD-TC-030988.json<br>TC-030996 → TD-TC-030996.json<br>TC-030997 → TD-TC-030997.json<br>TC-030998 → TD-TC-030998.json<br>TC-030999 → TD-TC-030999.json<br>TC-031001 → TD-TC-031001.json<br>TC-031002 → TD-TC-031002.json<br>TC-031004 → TD-TC-031004.json<br>TC-031005 → TD-TC-031005.json<br>TC-031006 → TD-TC-031006.json<br>TC-031007 → TD-TC-031007.json<br>TC-031009 → TD-TC-031009.json<br>TC-031010 → TD-TC-031010.json<br>TC-031011 → TD-TC-031011.json<br>TC-031012 → TD-TC-031012.json<br>TC-031015 → TD-TC-031015.json<br>TC-031017 → TD-TC-031017.json<br>TC-031025 → TD-TC-031025.json<br>TC-031026 → TD-TC-031026.json<br>TC-031027 → TD-TC-031027.json<br>TC-031030 → TD-TC-031030.json<br>TC-031031 → TD-TC-031031.json<br>TC-031032 → TD-TC-031032.json<br>TC-031034 → TD-TC-031034.json<br>TC-031036 → TD-TC-031036.json<br>TC-031038 → TD-TC-031038.json<br>TC-031039 → TD-TC-031039.json<br>TC-031041 → TD-TC-031041.json<br>TC-031042 → TD-TC-031042.json<br>TC-031043 → TD-TC-031043.json<br>TC-031044 → TD-TC-031044.json<br>TC-031046 → TD-TC-031046.json<br>TC-031047 → TD-TC-031047.json<br>TC-031048 → TD-TC-031048.json<br>TC-031049 → TD-TC-031049.json<br>TC-031052 → TD-TC-031052.json<br>TC-031054 → TD-TC-031054.json<br>TC-031062 → TD-TC-031062.json<br>TC-031063 → TD-TC-031063.json<br>TC-031064 → TD-TC-031064.json<br>TC-031067 → TD-TC-031067.json<br>TC-031069 → TD-TC-031069.json<br>TC-031070 → TD-TC-031070.json<br>TC-031071 → TD-TC-031071.json<br>TC-031072 → TD-TC-031072.json<br>TC-031074 → TD-TC-031074.json<br>TC-031075 → TD-TC-031075.json<br>TC-031076 → TD-TC-031076.json<br>TC-031077 → TD-TC-031077.json<br>TC-031080 → TD-TC-031080.json<br>TC-031082 → TD-TC-031082.json<br>TC-031090 → TD-TC-031090.json<br>TC-031091 → TD-TC-031091.json<br>TC-031092 → TD-TC-031092.json<br>TC-031095 → TD-TC-031095.json<br>TC-031097 → TD-TC-031097.json<br>TC-031098 → TD-TC-031098.json<br>TC-031099 → TD-TC-031099.json<br>TC-031100 → TD-TC-031100.json<br>TC-031102 → TD-TC-031102.json<br>TC-031103 → TD-TC-031103.json<br>TC-031104 → TD-TC-031104.json<br>TC-031105 → TD-TC-031105.json<br>TC-031108 → TD-TC-031108.json<br>TC-031110 → TD-TC-031110.json<br>TC-031118 → TD-TC-031118.json<br>TC-031119 → TD-TC-031119.json<br>TC-031120 → TD-TC-031120.json<br>TC-031123 → TD-TC-031123.json<br>TC-031125 → TD-TC-031125.json<br>TC-031126 → TD-TC-031126.json<br>TC-031127 → TD-TC-031127.json<br>TC-031128 → TD-TC-031128.json<br>TC-031130 → TD-TC-031130.json<br>TC-031131 → TD-TC-031131.json<br>TC-031132 → TD-TC-031132.json<br>TC-031133 → TD-TC-031133.json<br>TC-031136 → TD-TC-031136.json<br>TC-031137 → TD-TC-031137.json<br>TC-031145 → TD-TC-031145.json<br>TC-031146 → TD-TC-031146.json<br>TC-031150 → TD-TC-031150.json<br>TC-031151 → TD-TC-031151.json<br>TC-031153 → TD-TC-031153.json<br>TC-031154 → TD-TC-031154.json<br>TC-031155 → TD-TC-031155.json<br>TC-031156 → TD-TC-031156.json<br>TC-031158 → TD-TC-031158.json<br>TC-031159 → TD-TC-031159.json<br>TC-031160 → TD-TC-031160.json<br>TC-031161 → TD-TC-031161.json<br>TC-031164 → TD-TC-031164.json<br>TC-031166 → TD-TC-031166.json<br>TC-031174 → TD-TC-031174.json<br>TC-031175 → TD-TC-031175.json<br>TC-031176 → TD-TC-031176.json<br>TC-031179 → TD-TC-031179.json<br>TC-031181 → TD-TC-031181.json<br>TC-031183 → TD-TC-031183.json<br>TC-031185 → TD-TC-031185.json<br>TC-031187 → TD-TC-031187.json<br>TC-031190 → TD-TC-031190.json<br>TC-031193 → TD-TC-031193.json<br>TC-031196 → TD-TC-031196.json<br>TC-031199 → TD-TC-031199.json<br>TC-031202 → TD-TC-031202.json<br>TC-031205 → TD-TC-031205.json<br>TC-031206 → TD-TC-031206.json<br>TC-031207 → TD-TC-031207.json<br>TC-031208 → TD-TC-031208.json<br>TC-031209 → TD-TC-031209.json<br>TC-031210 → TD-TC-031210.json<br>TC-031211 → TD-TC-031211.json<br>TC-031212 → TD-TC-031212.json<br>TC-031213 → TD-TC-031213.json<br>TC-031214 → TD-TC-031214.json<br>TC-031215 → TD-TC-031215.json<br>TC-031216 → TD-TC-031216.json<br>TC-031217 → TD-TC-031217.json<br>TC-031218 → TD-TC-031218.json<br>TC-031219 → TD-TC-031219.json<br>TC-031220 → TD-TC-031220.json<br>TC-031221 → TD-TC-031221.json<br>TC-031222 → TD-TC-031222.json<br>TC-031223 → TD-TC-031223.json<br>TC-031224 → TD-TC-031224.json<br>TC-031225 → TD-TC-031225.json<br>TC-031226 → TD-TC-031226.json<br>TC-031227 → TD-TC-031227.json<br>TC-031228 → TD-TC-031228.json<br>TC-031229 → TD-TC-031229.json<br>TC-031230 → TD-TC-031230.json<br>TC-031231 → TD-TC-031231.json<br>TC-031232 → TD-TC-031232.json<br>TC-031233 → TD-TC-031233.json<br>TC-031234 → TD-TC-031234.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030939.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030940** (BR47_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-030940.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5567005151967265`**<br>• **Card Discretionary Block Data** = **`29112010502228147112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030940.json line 10](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-030940.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-031123 → TD-TC-031123.json<br>TC-031125 → TD-TC-031125.json<br>TC-031126 → TD-TC-031126.json<br>TC-031127 → TD-TC-031127.json<br>TC-031128 → TD-TC-031128.json<br>TC-031130 → TD-TC-031130.json<br>TC-031131 → TD-TC-031131.json<br>TC-031132 → TD-TC-031132.json<br>TC-031133 → TD-TC-031133.json<br>TC-031136 → TD-TC-031136.json<br>TC-031137 → TD-TC-031137.json<br>TC-031138 → TD-TC-031138.step1.purchase.json, TD-TC-031138.step2.timeout-reversal.json<br>TC-031141 → TD-TC-031141.step1.purchase.json, TD-TC-031141.step2.timeout-reversal.json<br>TC-031142 → TD-TC-031142.step1.purchase.json, TD-TC-031142.step2.timeout-reversal.json<br>TC-031143 → TD-TC-031143.step1.purchase.json, TD-TC-031143.step2.timeout-reversal.json, TD-TC-031143.step3.timeout-reversal.json, TD-TC-031143.step4.timeout-reversal.json<br>TC-031144 → TD-TC-031144.step1.purchase.json, TD-TC-031144.step2.totals.json<br>TC-031145 → TD-TC-031145.json<br>TC-031146 → TD-TC-031146.json<br>TC-031150 → TD-TC-031150.json<br>TC-031199 → TD-TC-031199.json<br>TC-031200 → TD-TC-031200.step1.return.json, TD-TC-031200.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567668251898142`**<br>• **Card Discretionary Block Data** = **`0929`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`311231`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-031123.json line 58](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-031123.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-031034 → TD-TC-031034.json<br>TC-031036 → TD-TC-031036.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Approval Number is empty (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** The field is empty, but the Approval Number is required on a reversal.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Populate Approval Number.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Required on reversals for matching information to the original purchase." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28), Element 5 Approval Number (Chapter 13): "Fixed length of six alphanumeric characters; space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**ATL105 2026-3, PDF p.361** (printed 13-28): definition of Element 5 Approval Number (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=361>)<br>
**Compendium p.58**: Element 5 Approval Number, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=58>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031034** (BR47_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-031034.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532491234663414`**<br>• **Card Discretionary Block Data** = **`2906`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`310341`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-031034.json line 23](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_data/TD-TC-031034.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-030956 → TD-TC-030956.step1.purchase.json, TD-TC-030956.step2.timeout-reversal.json<br>TC-030957 → TD-TC-030957.step1.purchase.json, TD-TC-030957.step2.timeout-reversal.json, TD-TC-030957.step3.timeout-reversal.json<br>TC-030959 → TD-TC-030959.step1.purchase.json, TD-TC-030959.step2.timeout-reversal.json<br>TC-030960 → TD-TC-030960.step1.purchase.json, TD-TC-030960.step2.timeout-reversal.json<br>TC-030961 → TD-TC-030961.step1.purchase.json, TD-TC-030961.step2.timeout-reversal.json, TD-TC-030961.step3.timeout-reversal.json, TD-TC-030961.step4.timeout-reversal.json<br>TC-030989 → TD-TC-030989.step1.purchase.json, TD-TC-030989.step2.timeout-reversal.json<br>TC-030990 → TD-TC-030990.step1.purchase.json, TD-TC-030990.step2.timeout-reversal.json, TD-TC-030990.step3.timeout-reversal.json<br>TC-030992 → TD-TC-030992.step1.purchase.json, TD-TC-030992.step2.timeout-reversal.json<br>TC-030993 → TD-TC-030993.step1.purchase.json, TD-TC-030993.step2.timeout-reversal.json<br>TC-030994 → TD-TC-030994.step1.purchase.json, TD-TC-030994.step2.timeout-reversal.json, TD-TC-030994.step3.timeout-reversal.json, TD-TC-030994.step4.timeout-reversal.json<br>TC-031018 → TD-TC-031018.step1.purchase.json, TD-TC-031018.step2.timeout-reversal.json<br>TC-031019 → TD-TC-031019.step1.purchase.json, TD-TC-031019.step2.timeout-reversal.json, TD-TC-031019.step3.timeout-reversal.json<br>TC-031021 → TD-TC-031021.step1.purchase.json, TD-TC-031021.step2.timeout-reversal.json<br>TC-031022 → TD-TC-031022.step1.purchase.json, TD-TC-031022.step2.timeout-reversal.json<br>TC-031023 → TD-TC-031023.step1.purchase.json, TD-TC-031023.step2.timeout-reversal.json, TD-TC-031023.step3.timeout-reversal.json, TD-TC-031023.step4.timeout-reversal.json<br>TC-031036 → TD-TC-031036.json<br>TC-031038 → TD-TC-031038.json<br>TC-031055 → TD-TC-031055.step1.purchase.json, TD-TC-031055.step2.timeout-reversal.json<br>TC-031056 → TD-TC-031056.step1.purchase.json, TD-TC-031056.step2.timeout-reversal.json, TD-TC-031056.step3.timeout-reversal.json<br>TC-031058 → TD-TC-031058.step1.purchase.json, TD-TC-031058.step2.timeout-reversal.json<br>TC-031059 → TD-TC-031059.step1.purchase.json, TD-TC-031059.step2.timeout-reversal.json<br>TC-031060 → TD-TC-031060.step1.purchase.json, TD-TC-031060.step2.timeout-reversal.json, TD-TC-031060.step3.timeout-reversal.json, TD-TC-031060.step4.timeout-reversal.json<br>TC-031083 → TD-TC-031083.step1.purchase.json, TD-TC-031083.step2.timeout-reversal.json<br>TC-031084 → TD-TC-031084.step1.purchase.json, TD-TC-031084.step2.timeout-reversal.json, TD-TC-031084.step3.timeout-reversal.json<br>TC-031086 → TD-TC-031086.step1.purchase.json, TD-TC-031086.step2.timeout-reversal.json<br>TC-031087 → TD-TC-031087.step1.purchase.json, TD-TC-031087.step2.timeout-reversal.json<br>TC-031088 → TD-TC-031088.step1.purchase.json, TD-TC-031088.step2.timeout-reversal.json, TD-TC-031088.step3.timeout-reversal.json, TD-TC-031088.step4.timeout-reversal.json<br>TC-031111 → TD-TC-031111.step1.purchase.json, TD-TC-031111.step2.timeout-reversal.json<br>TC-031112 → TD-TC-031112.step1.purchase.json, TD-TC-031112.step2.timeout-reversal.json, TD-TC-031112.step3.timeout-reversal.json<br>TC-031114 → TD-TC-031114.step1.purchase.json, TD-TC-031114.step2.timeout-reversal.json<br>TC-031115 → TD-TC-031115.step1.purchase.json, TD-TC-031115.step2.timeout-reversal.json<br>TC-031116 → TD-TC-031116.step1.purchase.json, TD-TC-031116.step2.timeout-reversal.json, TD-TC-031116.step3.timeout-reversal.json, TD-TC-031116.step4.timeout-reversal.json<br>TC-031138 → TD-TC-031138.step1.purchase.json, TD-TC-031138.step2.timeout-reversal.json<br>TC-031139 → TD-TC-031139.step1.purchase.json, TD-TC-031139.step2.timeout-reversal.json, TD-TC-031139.step3.timeout-reversal.json<br>TC-031141 → TD-TC-031141.step1.purchase.json, TD-TC-031141.step2.timeout-reversal.json<br>TC-031142 → TD-TC-031142.step1.purchase.json, TD-TC-031142.step2.timeout-reversal.json<br>TC-031143 → TD-TC-031143.step1.purchase.json, TD-TC-031143.step2.timeout-reversal.json, TD-TC-031143.step3.timeout-reversal.json, TD-TC-031143.step4.timeout-reversal.json<br>TC-031167 → TD-TC-031167.step1.purchase.json, TD-TC-031167.step2.timeout-reversal.json<br>TC-031168 → TD-TC-031168.step1.purchase.json, TD-TC-031168.step2.timeout-reversal.json, TD-TC-031168.step3.timeout-reversal.json<br>TC-031170 → TD-TC-031170.step1.purchase.json, TD-TC-031170.step2.timeout-reversal.json<br>TC-031171 → TD-TC-031171.step1.purchase.json, TD-TC-031171.step2.timeout-reversal.json<br>TC-031172 → TD-TC-031172.step1.purchase.json, TD-TC-031172.step2.timeout-reversal.json, TD-TC-031172.step3.timeout-reversal.json, TD-TC-031172.step4.timeout-reversal.json<br>TC-031179 → TD-TC-031179.json<br>TC-031180 → TD-TC-031180.step1.return.json, TD-TC-031180.step2.totals.json<br>TC-031181 → TD-TC-031181.json<br>TC-031183 → TD-TC-031183.json<br>TC-031184 → TD-TC-031184.step1.return.json, TD-TC-031184.step2.totals.json<br>TC-031185 → TD-TC-031185.json<br>TC-031187 → TD-TC-031187.json<br>TC-031188 → TD-TC-031188.step1.return.json, TD-TC-031188.step2.totals.json<br>TC-031190 → TD-TC-031190.json<br>TC-031191 → TD-TC-031191.step1.return.json, TD-TC-031191.step2.totals.json<br>TC-031193 → TD-TC-031193.json<br>TC-031194 → TD-TC-031194.step1.return.json, TD-TC-031194.step2.totals.json<br>TC-031196 → TD-TC-031196.json<br>TC-031197 → TD-TC-031197.step1.return.json, TD-TC-031197.step2.totals.json<br>TC-031199 → TD-TC-031199.json<br>TC-031200 → TD-TC-031200.step1.return.json, TD-TC-031200.step2.totals.json<br>TC-031202 → TD-TC-031202.json<br>TC-031203 → TD-TC-031203.step1.return.json, TD-TC-031203.step2.totals.json<br>TC-031221 → TD-TC-031221.json<br>TC-031222 → TD-TC-031222.json<br>TC-031223 → TD-TC-031223.json<br>TC-031224 → TD-TC-031224.json<br>TC-031225 → TD-TC-031225.json<br>TC-031226 → TD-TC-031226.json<br>TC-031227 → TD-TC-031227.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-031034.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030956** (BR47_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-030956.step1.purchase.json`, `TD-TC-030956.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030956.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5569590061614972`**<br>• **Card Discretionary Block Data** = **`0731`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-030956.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5569590061614972`**<br>• **Card Discretionary Block Data** = **`0731`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309561`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-030940 → TD-TC-030940.json<br>TC-030946 → TD-TC-030946.json<br>TC-030947 → TD-TC-030947.json<br>TC-030953 → TD-TC-030953.json<br>TC-030972 → TD-TC-030972.json<br>TC-030978 → TD-TC-030978.json<br>TC-030979 → TD-TC-030979.json<br>TC-030985 → TD-TC-030985.json<br>TC-031002 → TD-TC-031002.json<br>TC-031009 → TD-TC-031009.json<br>TC-031015 → TD-TC-031015.json<br>TC-031039 → TD-TC-031039.json<br>TC-031046 → TD-TC-031046.json<br>TC-031052 → TD-TC-031052.json<br>TC-031067 → TD-TC-031067.json<br>TC-031074 → TD-TC-031074.json<br>TC-031080 → TD-TC-031080.json<br>TC-031095 → TD-TC-031095.json<br>TC-031102 → TD-TC-031102.json<br>TC-031108 → TD-TC-031108.json<br>TC-031123 → TD-TC-031123.json<br>TC-031130 → TD-TC-031130.json<br>TC-031136 → TD-TC-031136.json<br>TC-031151 → TD-TC-031151.json<br>TC-031158 → TD-TC-031158.json<br>TC-031164 → TD-TC-031164.json<br>TC-031235 → TD-TC-031235.json<br>TC-031236 → TD-TC-031236.json<br>TC-031237 → TD-TC-031237.json<br>TC-031240 → TD-TC-031240.json<br>TC-031241 → TD-TC-031241.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030940** (BR47_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-030940.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567005151967265`**<br>• **Card Discretionary Block Data** = **`29112010502228147112`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`309401`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-031244 → TD-TC-031244.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031244** (BR47_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-031244.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5568728824404395`**<br>• **Card Discretionary Block Data** = **`31052019386195306012`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`312441`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/bank_of_america_direct_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-030939`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 → Table 078.**<br><br>Worklist main A1 (30-11): Opened TD-TC-030939/030940/030941.json; they send a non-fuel product (400 = General merchandise, compendium p.284) in DS 102 without Table 078, but the rule names MasterCard Enhanced Fleet EMV and does not say Table 078 is mandatory for this card - BUYPASS must confirm.<br><br>**Action:** Element 243 measurement code carried in Table 078 sub-table 14 for non-fuel products<br><br>**Recorded review:** `6fed9ac0`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030939** (BR47_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030939.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 → Table 078`<br><br>**Step 2: What the test data sends / setup.** `Segment 102 Product Code 400 (General merchandise, non-fuel), no Table 078 in Segment 111` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): Opened TD-TC-030939/030940/030941.json; they send a non-fuel product (400 = General merchandise, compendium p.284) in DS 102 without Table 078, but the rule names MasterCard Enhanced Fleet EMV and does not say Table 078 is mandatory for this card - BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** Element 243 measurement code carried in Table 078 sub-table 14 for non-fuel products

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A8 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3<br><br>**Recorded review:** `a7a1586b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A9 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `1ab3ac08`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A10 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 039 returned only when the request had I-049/26<br><br>**Recorded review:** `64e8305a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when the request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A11 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `303e003d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A12 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `aed4827e`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A13 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `791aba5d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A14 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 047 returned only for Visa with I-049/30 in the request<br><br>**Recorded review:** `b1352146`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-031123/031125/031126; Prompt Code 0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): Opened TD-TC-031123/031125/031126.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30 in the request

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-030969`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened TD-TC-030969.json; 001 is a valid Appendix E code but a fleet card type on a PINless debit card, while other tests of this run send 020; no compendium rule fixes the card type for Bank of America PINless debit - BUYPASS must confirm.<br><br>**Action:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `173573e9`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030969** (BR47_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-030969.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 (Card Type 001 BUYPASS fleet) on a Bank of America PINless debit issuer-decline test` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-030969.json; 001 is a valid Appendix E code but a fleet card type on a PINless debit card, while other tests of this run send 020; no compendium rule fixes the card type for Bank of America PINless debit - BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-030951`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): Opened TD-TC-030951 step1; expiry-only card data on a chip test - precedent G-14 (D-13 expiry-only on chip/stripe tests): NEEDS_SME.<br><br>**Action:** Track 2 data after the '=' or a keyed entry mode<br><br>**Recorded review:** `e9d9062b`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-010<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030951** (BR47_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030951.step1.purchase.json`, `TD-TC-030951.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0932 with Table 005 = 051 (chip)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened TD-TC-030951 step1; expiry-only card data on a chip test - precedent G-14 (D-13 expiry-only on chip/stripe tests): NEEDS_SME. ⚠️<br><br>**Step 4: Action.** Track 2 data after the '=' or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-030939`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened TD-TC-030939.json; 001 is a valid Appendix E code but a fleet card type on a Bank of America PINless debit card, and no compendium rule says which card type (020 or a debit type) PINless debit uses - BUYPASS must confirm.<br><br>**Action:** validator expects Card Type 020 (Credit)<br><br>**Recorded review:** `0851e661`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030939** (BR47_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030939.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0001 (Card Type 001 BUYPASS fleet) with a Fleet Data Segment` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-030939.json; 001 is a valid Appendix E code but a fleet card type on a Bank of America PINless debit card, and no compendium rule says which card type (020 or a debit type) PINless debit uses - BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-031034`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened test case TC-031034 and TD-TC-031034.json; several acceptable response codes without a stated host setup, and the test itself asks whether the reversal is supported - precedent G-14: NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `8a5b7663`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031034** (BR47_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-031034.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (Purchase Reversal, support to confirm)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened test case TC-031034 and TD-TC-031034.json; several acceptable response codes without a stated host setup, and the test itself asks whether the reversal is supported - precedent G-14: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-031123`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-031123.json; no compendium rule states the expiry format for entry mode 10 stored credentials, so BUYPASS must confirm.<br><br>**Action:** expiry format for stored credentials as stated by BUYPASS<br><br>**Recorded review:** `721d54fa`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031123** (BR47_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-031123.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0929 with Table 005 = 101 (Credential on File)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-031123.json; no compendium rule states the expiry format for entry mode 10 stored credentials, so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials as stated by BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-031180`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): Opened TD-TC-031180 step1 (return 7020, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts.<br><br>**Action:** negative amount (-1500), whose representation ATL105 does not define<br><br>**Recorded review:** `9b49c37b`; **NEEDS_SME**; confidence `medium`; rules read: CODE-RULE-052<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031180** (BR47_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-031180.step1.return.json`, `TD-TC-031180.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 totals → Segment 105 → CardTypeTotalAmount / GrandTotal`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000 after a 1500 Merchandise Return` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-031180 step1 (return 7020, 1500) and step2 totals; CODE-RULE-052 makes the return amount negative but no rule gives a sign for the totals amounts. ⚠️<br><br>**Step 4: Action.** negative amount (-1500), whose representation ATL105 does not define

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-030984 → TD-TC-030984.step1.purchase.json, TD-TC-030984.step2.timeout-reversal.json<br>TC-031014 → TD-TC-031014.step1.purchase.json, TD-TC-031014.step2.timeout-reversal.json<br>TC-031051 → TD-TC-031051.step1.purchase.json, TD-TC-031051.step2.timeout-reversal.json<br>TC-031079 → TD-TC-031079.step1.purchase.json, TD-TC-031079.step2.timeout-reversal.json<br>TC-031107 → TD-TC-031107.step1.purchase.json, TD-TC-031107.step2.timeout-reversal.json<br>TC-031135 → TD-TC-031135.step1.purchase.json, TD-TC-031135.step2.timeout-reversal.json<br>TC-031163 → TD-TC-031163.step1.purchase.json, TD-TC-031163.step2.timeout-reversal.json<br>TC-031243 → TD-TC-031243.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030984** (BR47_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030984.step1.purchase.json`, `TD-TC-030984.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-030984.step2.timeout-reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-031035`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TD-TC-031035.json; ATL105 section 10.3.2 (PDF p.104) lists only Purchase, Merchandise Return/Refund and Time-out Reversal as supported for PINless POS Debit, so the 'not supported' premise does exist in ATL105.<br><br>**Conclusion:** a premise stated by ATL105<br><br>**Recorded review:** `90e77e6d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-031035** (BR47_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Bank of America Direct PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-031035.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `C001 Mail/Phone Reversal on a PINless POS Debit card` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-031035.json; ATL105 section 10.3.2 (PDF p.104) lists only Purchase, Merchandise Return/Refund and Time-out Reversal as supported for PINless POS Debit, so the 'not supported' premise does exist in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a premise stated by ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-030952`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened TD-TC-030952 step1/step2; the time-out reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats it as an environment value, not a test data defect.<br><br>**Conclusion:** a second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `fa0bbd8c`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/bank_of_america_direct_pinless_debit/Bank_of_America_Direct_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030952** (BR47_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030952.step1.purchase.json`, `TD-TC-030952.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 time-out reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TD-TC-030952 step1/step2; the time-out reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats it as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
