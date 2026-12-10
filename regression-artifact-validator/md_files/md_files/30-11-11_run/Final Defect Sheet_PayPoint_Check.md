# Run Set 30-11-2026: Defect Sheet (PayPoint Check, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/paypoint_check/test_cases/test_cases.jsonl>) (177 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/paypoint_check/test_data>) (185 files)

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

**Main:** `atl105-full-generated-cd7593a75c`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `paypoint_check:main:20261130-222548-5ccbaa` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 3 · FAIL 173 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [PayPoint_Check_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md>) · easy-read: [PayPoint_Check_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md>)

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

1-5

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

6-9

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

10-20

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

21-22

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (11 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

10-20

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (2 results)

</td>
<td align="left" valign="top">

21-22

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `paypoint_check@20261130-222548-5ccbaa`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**8 TCs** (Main)<br>TC-033190 → TD-TC-033190.json<br>TC-033193 → TD-TC-033193.json<br>TC-033320 → TD-TC-033320.json<br>TC-033322 → TD-TC-033322.json<br>TC-033323 → TD-TC-033323.json<br>TC-033324 → TD-TC-033324.json<br>TC-033331 → TD-TC-033331.json<br>TC-033333 → TD-TC-033333.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Other negative tests that break a second rule besides the one under test)<br>`D-09`

</td>
<td align="left" valign="top">

**Other negative tests that break a second rule besides the one under test.**<br><br>**What the checker reports:** 'C041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033188.<br><br>**Fix:** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.539** (printed Appendix G-2), Appendix G. Valid Transaction Type Codes: "C Mail/Phone Reversal Mail/Telephone reversal/void" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=539>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033190** (BR53_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) → declined<br>**File:** `TD-TC-033190.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `C` + `041` ⚠️<br>• **Account Number** = **`5533193520249556`**<br>• **Card Discretionary Block Data** = **`3004`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331901`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RURXM6CFHGSM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`8336065570`**<br>• **Customer Last Name** = **`S2I4X3Z010CV00EWY2K1OKS3`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** 'C041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `C041` ⚠️<br>• **Expected** = A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type 'C' = Mail/Phone Reversal; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-033190.json line 10](<../../../../30_11_11_full_run/paypoint_check/test_data/TD-TC-033190.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**163 TCs** (Main)<br>TC-033120 → TD-TC-033120.json<br>TC-033121 → TD-TC-033121.json<br>TC-033122 → TD-TC-033122.json<br>TC-033123 → TD-TC-033123.json<br>TC-033124 → TD-TC-033124.json<br>TC-033125 → TD-TC-033125.json<br>TC-033126 → TD-TC-033126.json<br>TC-033127 → TD-TC-033127.json<br>TC-033128 → TD-TC-033128.json<br>TC-033129 → TD-TC-033129.json<br>TC-033130 → TD-TC-033130.json<br>TC-033131 → TD-TC-033131.json<br>TC-033132 → TD-TC-033132.json<br>TC-033133 → TD-TC-033133.step1.purchase.json, TD-TC-033133.step2.totals.json<br>TC-033134 → TD-TC-033134.json<br>TC-033135 → TD-TC-033135.json<br>TC-033136 → TD-TC-033136.json<br>TC-033137 → TD-TC-033137.json<br>TC-033138 → TD-TC-033138.json<br>TC-033139 → TD-TC-033139.json<br>TC-033141 → TD-TC-033141.json<br>TC-033142 → TD-TC-033142.json<br>TC-033143 → TD-TC-033143.json<br>TC-033144 → TD-TC-033144.json<br>TC-033145 → TD-TC-033145.json<br>TC-033146 → TD-TC-033146.json<br>TC-033147 → TD-TC-033147.json<br>TC-033148 → TD-TC-033148.json<br>TC-033149 → TD-TC-033149.json<br>TC-033150 → TD-TC-033150.json<br>TC-033151 → TD-TC-033151.json<br>TC-033152 → TD-TC-033152.json<br>TC-033153 → TD-TC-033153.json<br>TC-033154 → TD-TC-033154.json<br>TC-033155 → TD-TC-033155.json<br>TC-033156 → TD-TC-033156.json<br>TC-033157 → TD-TC-033157.step1.purchase.json, TD-TC-033157.step2.totals.json<br>TC-033158 → TD-TC-033158.json<br>TC-033159 → TD-TC-033159.json<br>TC-033160 → TD-TC-033160.json<br>TC-033161 → TD-TC-033161.json<br>TC-033163 → TD-TC-033163.json<br>TC-033164 → TD-TC-033164.json<br>TC-033166 → TD-TC-033166.json<br>TC-033167 → TD-TC-033167.json<br>TC-033168 → TD-TC-033168.json<br>TC-033169 → TD-TC-033169.json<br>TC-033171 → TD-TC-033171.json<br>TC-033172 → TD-TC-033172.json<br>TC-033173 → TD-TC-033173.json<br>TC-033174 → TD-TC-033174.json<br>TC-033175 → TD-TC-033175.json<br>TC-033177 → TD-TC-033177.json<br>TC-033178 → TD-TC-033178.step1.purchase.json, TD-TC-033178.step2.totals.json<br>TC-033179 → TD-TC-033179.json<br>TC-033180 → TD-TC-033180.json<br>TC-033181 → TD-TC-033181.json<br>TC-033184 → TD-TC-033184.json<br>TC-033185 → TD-TC-033185.json<br>TC-033186 → TD-TC-033186.json<br>TC-033187 → TD-TC-033187.json<br>TC-033189 → TD-TC-033189.json<br>TC-033191 → TD-TC-033191.json<br>TC-033192 → TD-TC-033192.json<br>TC-033194 → TD-TC-033194.json<br>TC-033195 → TD-TC-033195.json<br>TC-033197 → TD-TC-033197.json<br>TC-033198 → TD-TC-033198.json<br>TC-033199 → TD-TC-033199.json<br>TC-033200 → TD-TC-033200.json<br>TC-033202 → TD-TC-033202.json<br>TC-033203 → TD-TC-033203.json<br>TC-033204 → TD-TC-033204.json<br>TC-033205 → TD-TC-033205.json<br>TC-033206 → TD-TC-033206.json<br>TC-033208 → TD-TC-033208.json<br>TC-033209 → TD-TC-033209.step1.purchase.json, TD-TC-033209.step2.totals.json<br>TC-033210 → TD-TC-033210.json<br>TC-033211 → TD-TC-033211.json<br>TC-033212 → TD-TC-033212.json<br>TC-033215 → TD-TC-033215.json<br>TC-033217 → TD-TC-033217.json<br>TC-033218 → TD-TC-033218.json<br>TC-033219 → TD-TC-033219.json<br>TC-033220 → TD-TC-033220.json<br>TC-033222 → TD-TC-033222.json<br>TC-033223 → TD-TC-033223.json<br>TC-033224 → TD-TC-033224.json<br>TC-033225 → TD-TC-033225.json<br>TC-033227 → TD-TC-033227.json<br>TC-033229 → TD-TC-033229.json<br>TC-033230 → TD-TC-033230.step1.purchase.json, TD-TC-033230.step2.totals.json<br>TC-033231 → TD-TC-033231.json<br>TC-033232 → TD-TC-033232.json<br>TC-033233 → TD-TC-033233.json<br>TC-033236 → TD-TC-033236.json<br>TC-033238 → TD-TC-033238.json<br>TC-033239 → TD-TC-033239.json<br>TC-033240 → TD-TC-033240.json<br>TC-033241 → TD-TC-033241.json<br>TC-033243 → TD-TC-033243.json<br>TC-033244 → TD-TC-033244.json<br>TC-033245 → TD-TC-033245.json<br>TC-033246 → TD-TC-033246.json<br>TC-033247 → TD-TC-033247.json<br>TC-033249 → TD-TC-033249.json<br>TC-033250 → TD-TC-033250.step1.purchase.json, TD-TC-033250.step2.totals.json<br>TC-033251 → TD-TC-033251.json<br>TC-033252 → TD-TC-033252.json<br>TC-033253 → TD-TC-033253.json<br>TC-033256 → TD-TC-033256.json<br>TC-033258 → TD-TC-033258.json<br>TC-033259 → TD-TC-033259.json<br>TC-033260 → TD-TC-033260.json<br>TC-033261 → TD-TC-033261.json<br>TC-033263 → TD-TC-033263.json<br>TC-033264 → TD-TC-033264.json<br>TC-033265 → TD-TC-033265.json<br>TC-033266 → TD-TC-033266.json<br>TC-033267 → TD-TC-033267.json<br>TC-033268 → TD-TC-033268.json<br>TC-033269 → TD-TC-033269.step1.purchase.json, TD-TC-033269.step2.totals.json<br>TC-033270 → TD-TC-033270.json<br>TC-033271 → TD-TC-033271.json<br>TC-033275 → TD-TC-033275.json<br>TC-033276 → TD-TC-033276.json<br>TC-033278 → TD-TC-033278.json<br>TC-033279 → TD-TC-033279.json<br>TC-033280 → TD-TC-033280.json<br>TC-033281 → TD-TC-033281.json<br>TC-033283 → TD-TC-033283.json<br>TC-033284 → TD-TC-033284.json<br>TC-033285 → TD-TC-033285.json<br>TC-033286 → TD-TC-033286.json<br>TC-033287 → TD-TC-033287.json<br>TC-033289 → TD-TC-033289.json<br>TC-033290 → TD-TC-033290.step1.purchase.json, TD-TC-033290.step2.totals.json<br>TC-033291 → TD-TC-033291.json<br>TC-033292 → TD-TC-033292.json<br>TC-033293 → TD-TC-033293.json<br>TC-033296 → TD-TC-033296.json<br>TC-033297 → TD-TC-033297.json<br>TC-033298 → TD-TC-033298.json<br>TC-033299 → TD-TC-033299.json<br>TC-033300 → TD-TC-033300.json<br>TC-033301 → TD-TC-033301.json<br>TC-033302 → TD-TC-033302.json<br>TC-033303 → TD-TC-033303.json<br>TC-033304 → TD-TC-033304.json<br>TC-033305 → TD-TC-033305.json<br>TC-033306 → TD-TC-033306.json<br>TC-033307 → TD-TC-033307.json<br>TC-033308 → TD-TC-033308.json<br>TC-033309 → TD-TC-033309.json<br>TC-033310 → TD-TC-033310.json<br>TC-033311 → TD-TC-033311.json<br>TC-033312 → TD-TC-033312.json<br>TC-033313 → TD-TC-033313.json<br>TC-033314 → TD-TC-033314.json<br>TC-033315 → TD-TC-033315.json<br>TC-033316 → TD-TC-033316.json<br>TC-033317 → TD-TC-033317.json<br>TC-033318 → TD-TC-033318.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0041' has Card Type '041', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033119.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033120** (BR53_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-033120.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041` ⚠️<br>• **Account Number** = **`5532826341905184`**<br>• **Card Discretionary Block Data** = **`27122012185988261310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0041' has Card Type '041', not 020 (Credit). ⚠️<br>• **Actual** = `0041` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '041' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-033120.json line 10](<../../../../30_11_11_full_run/paypoint_check/test_data/TD-TC-033120.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**15 TCs** (Main)<br>TC-033256 → TD-TC-033256.json<br>TC-033258 → TD-TC-033258.json<br>TC-033259 → TD-TC-033259.json<br>TC-033260 → TD-TC-033260.json<br>TC-033261 → TD-TC-033261.json<br>TC-033263 → TD-TC-033263.json<br>TC-033264 → TD-TC-033264.json<br>TC-033265 → TD-TC-033265.json<br>TC-033266 → TD-TC-033266.json<br>TC-033267 → TD-TC-033267.json<br>TC-033268 → TD-TC-033268.json<br>TC-033269 → TD-TC-033269.step1.purchase.json, TD-TC-033269.step2.totals.json<br>TC-033270 → TD-TC-033270.json<br>TC-033271 → TD-TC-033271.json<br>TC-033275 → TD-TC-033275.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5533192783468432`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`332561`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`D7M4QVEWZ1NY…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`4912742686`**<br>• **Customer Last Name** = **`16M6UA9GHO0RUG7KE1CKFQZG`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-033256.json line 41](<../../../../30_11_11_full_run/paypoint_check/test_data/TD-TC-033256.json#L41>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-033133 → TD-TC-033133.step1.purchase.json, TD-TC-033133.step2.totals.json<br>TC-033157 → TD-TC-033157.step1.purchase.json, TD-TC-033157.step2.totals.json<br>TC-033178 → TD-TC-033178.step1.purchase.json, TD-TC-033178.step2.totals.json<br>TC-033209 → TD-TC-033209.step1.purchase.json, TD-TC-033209.step2.totals.json<br>TC-033230 → TD-TC-033230.step1.purchase.json, TD-TC-033230.step2.totals.json<br>TC-033250 → TD-TC-033250.step1.purchase.json, TD-TC-033250.step2.totals.json<br>TC-033269 → TD-TC-033269.step1.purchase.json, TD-TC-033269.step2.totals.json<br>TC-033290 → TD-TC-033290.step1.purchase.json, TD-TC-033290.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'CK  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033133** (BR53_TS1_TC18)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-033133.step1.purchase.json`, `TD-TC-033133.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-033133.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`088`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560972349621012`**<br>• **Card Discretionary Block Data** = **`28082016596951133510`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-033133.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`SLBKGPQW`**<br>• **Software Version** = **`JGQOPNEZ`**<br>• **Firmware Version** = **`56CZAXU2`**<br>• **Sequence Number** = **`331332`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`CK  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'CK  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `CK  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-033133.step2.totals.json line 20](<../../../../30_11_11_full_run/paypoint_check/test_data/TD-TC-033133.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-033189 → TD-TC-033189.json<br>TC-033192 → TD-TC-033192.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033189** (BR53_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-033189.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `041`<br>• **Account Number** = **`5532427589799171`**<br>• **Card Discretionary Block Data** = **`3003`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331891`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RURXM6CFHGSM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`8336065570`**<br>• **Customer Last Name** = **`S2I4X3Z010CV00EWY2K1OKS3`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-033189.json line 23](<../../../../30_11_11_full_run/paypoint_check/test_data/TD-TC-033189.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033320 → TD-TC-033320.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-033190.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033320** (BR53_TS5_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture Check Data Segment omitted where requires it → declined"*<br>**Goal:** Check Data Segment (segment 110) omitted where p.244 requires it<br>**File:** `TD-TC-033320.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5533149009190067`**<br>• **Card Discretionary Block Data** = **`1027`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`333201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** PDF p.244 (printed 12-27) mentions the segment but does not make it required. The test case's own citation for p.244 (spec_basis, ATL105) reads "Required for Number manually keyed check data." - it says nothing about Check Data Segment. Section 11.1 lists Segment 110 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `Check Data Segment (segment 110) omitted where p.244 requires it`; expected Response Code `1`; `spec_basis[0]` = p.244: "Required for Number manually keyed check data." ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 168](<../../../../30_11_11_full_run/paypoint_check/test_cases/test_cases.jsonl#L168>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**4 TCs** (Main)<br>TC-033187 → TD-TC-033187.json<br>TC-033191 → TD-TC-033191.json<br>TC-033192 → TD-TC-033192.json<br>TC-033194 → TD-TC-033194.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-033189.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033187** (BR53_TS3_TC19)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → approved"*<br>**Goal:** Happy path: Merchandise Return as described on p.72 (support to confirm)<br>**File:** `TD-TC-033187.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 110, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `7` + `041`<br>• **Account Number** = **`5560887902539452`**<br>• **Card Discretionary Block Data** = **`27051010208548948410`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331871`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Check Data Segment (Segment 110), Length `112`.**<br>• **MICR Data** = **`RURXM6CFHGSM…`** (50 characters)<br>• **Check Type** = **`P`**<br>• **Customer Phone Number** = **`8336065570`**<br>• **Customer Last Name** = **`S2I4X3Z010CV00EWY2K1OKS3`**<br>• **Check Issue Date** = **`06152025`**<br>• **Alternate MICRIND** = **`Y`**<br><br>**Step 4: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`901`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the return step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 1)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 62](<../../../../30_11_11_full_run/paypoint_check/test_cases/test_cases.jsonl#L62>)) → `expected_response.response_code (step 1)`

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-033120 → TD-TC-033120.json<br>TC-033126 → TD-TC-033126.json<br>TC-033127 → TD-TC-033127.json<br>TC-033131 → TD-TC-033131.json<br>TC-033143 → TD-TC-033143.json<br>TC-033149 → TD-TC-033149.json<br>TC-033150 → TD-TC-033150.json<br>TC-033154 → TD-TC-033154.json<br>TC-033164 → TD-TC-033164.json<br>TC-033171 → TD-TC-033171.json<br>TC-033175 → TD-TC-033175.json<br>TC-033195 → TD-TC-033195.json<br>TC-033202 → TD-TC-033202.json<br>TC-033206 → TD-TC-033206.json<br>TC-033215 → TD-TC-033215.json<br>TC-033222 → TD-TC-033222.json<br>TC-033227 → TD-TC-033227.json<br>TC-033229 → TD-TC-033229.json<br>TC-033236 → TD-TC-033236.json<br>TC-033243 → TD-TC-033243.json<br>TC-033247 → TD-TC-033247.json<br>TC-033256 → TD-TC-033256.json<br>TC-033263 → TD-TC-033263.json<br>TC-033267 → TD-TC-033267.json<br>TC-033276 → TD-TC-033276.json<br>TC-033283 → TD-TC-033283.json<br>TC-033287 → TD-TC-033287.json<br>TC-033320 → TD-TC-033320.json<br>TC-033322 → TD-TC-033322.json<br>TC-033323 → TD-TC-033323.json<br>TC-033324 → TD-TC-033324.json<br>TC-033327 → TD-TC-033327.json<br>TC-033328 → TD-TC-033328.json<br>TC-033329 → TD-TC-033329.json<br>TC-033331 → TD-TC-033331.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033120** (BR53_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-033120.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5532826341905184`**<br>• **Card Discretionary Block Data** = **`27122012185988261310`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`331201`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/paypoint_check/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-033333 → TD-TC-033333.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033333** (BR53_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-033333.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `041`<br>• **Account Number** = **`5560915252925516`**<br>• **Card Discretionary Block Data** = **`27082016911551181610`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`333331`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 177](<../../../../30_11_11_full_run/paypoint_check/test_cases/test_cases.jsonl#L177>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/18; response K-034.**<br><br>Worklist main A4 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-034 against its request gate<br><br>**Recorded review:** `139ec389`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/18; response K-034`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 18 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-034 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/22; response K-038.**<br><br>Worklist main A5 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-038 against its request gate<br><br>**Recorded review:** `d02529ed`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/22; response K-038`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 22 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-038 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/26; response K-039.**<br><br>Worklist main A6 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-039 against its request gate<br><br>**Recorded review:** `9d34765f`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/26; response K-039`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 26 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-039 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/25; response K-044.**<br><br>Worklist main A7 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-044 against its request gate<br><br>**Recorded review:** `2c87515b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/25; response K-044`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 25 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-044 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/27; response K-045.**<br><br>Worklist main A8 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-045 against its request gate<br><br>**Recorded review:** `2da97c46`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/27; response K-045`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 27 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-045 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/28; response K-046.**<br><br>Worklist main A9 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-046 against its request gate<br><br>**Recorded review:** `f6cc1e24`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/28; response K-046`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 28 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-046 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Request I-049/30; response K-047.**<br><br>Worklist main A10 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request.<br><br>**Action:** Check returned K-047 against its request gate<br><br>**Recorded review:** `39dd75a7`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Request I-049/30; response K-047`<br><br>**Step 2: What the test data sends / setup.** `I-049=021C; sub-table 30 absent; no captured response` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-033256.json: Table 049 = 021C carries only sub-table 02. The rule is about data returned in the response; no response is in the run, so it cannot be certified from the request. ⚠️<br><br>**Step 4: Action.** Check returned K-047 against its request gate

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-033188`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C1 (30-11): Opened the request: Prompt Code U041; the finding's basis (not 020 Credit) does not fit PayPoint Check, but Transaction Type U is the deliberate violation (G-08) and Card Type 041 is 'Certegy (Formerly Telecredit) Check' while Appendix E also lists 045 Generic check; which check card type PayPoint uses needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed card type for PayPoint Check<br><br>**Recorded review:** `2584eadb`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033188** (BR53_TS3_TC20)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Void of a Merchandise Return sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) → declined<br>**File:** `TD-TC-033188.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `U041` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): Opened the request: Prompt Code U041; the finding's basis (not 020 Credit) does not fit PayPoint Check, but Transaction Type U is the deliberate violation (G-08) and Card Type 041 is 'Certegy (Formerly Telecredit) Check' while Appendix E also lists 045 Generic check; which check card type PayPoint uses needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for PayPoint Check

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-033119`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C3 (30-11): Opened the request: Prompt Code 0041; the finding's basis (not 020 Credit) does not fit PayPoint Check, but Card Type 041 is 'Certegy (Formerly Telecredit) Check' while Appendix E also lists 045 Generic check; which check card type PayPoint uses needs BUYPASS.<br><br>**Action:** BUYPASS-confirmed card type for PayPoint Check<br><br>**Recorded review:** `56f1d96c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033119** (BR53_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033119.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0041` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): Opened the request: Prompt Code 0041; the finding's basis (not 020 Credit) does not fit PayPoint Check, but Card Type 041 is 'Certegy (Formerly Telecredit) Check' while Appendix E also lists 045 Generic check; which check card type PayPoint uses needs BUYPASS. ⚠️<br><br>**Step 4: Action.** BUYPASS-confirmed card type for PayPoint Check

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-033189`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C5 (30-11): Opened the test case and its request: the Purchase Reversal test is itself an SME question (check supports Purchase only) and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent).<br><br>**Action:** One BUYPASS-confirmed Response Code<br><br>**Recorded review:** `62020520`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033189** (BR53_TS3_TC21)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-033189.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `value null; acceptable 0 or 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened the test case and its request: the Purchase Reversal test is itself an SME question (check supports Purchase only) and accepts 0 or 2. Several acceptable codes without a stated host setup (precedent). ⚠️<br><br>**Step 4: Action.** One BUYPASS-confirmed Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-033256`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C6 (30-11): Opened TD-TC-033256.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout.<br><br>**Action:** Clarify expiry format for stored credentials<br><br>**Recorded review:** `6e859051`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-A-RULE-036<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033256** (BR53_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-033256.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0728; entry mode 10` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TD-TC-033256.json: Table 005 = 101 (stored credential), not manual entry; the MMYY rule is conditional on manually keyed cards and does not decide the COF layout. ⚠️<br><br>**Step 4: Action.** Clarify expiry format for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-033190`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C2 (30-11): Opened the test case and TD-TC-033190.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.8.2 (check, PDF p.130: Purchase only) has no Mail/Phone transactions, so the premise is in ATL105.<br><br>**Conclusion:** Premise backed by the brand's supported-transaction list<br><br>**Recorded review:** `0673098d`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033190** (BR53_TS3_TC22)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 PayPoint Check card (transaction not supported) → declined<br>**File:** `TD-TC-033190.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Prompt Code C) declared not supported` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened the test case and TD-TC-033190.json (Transaction Type C). The finding cites the credit list (Section 10.1.2); this BR's own list in Section 10.8.2 (check, PDF p.130: Purchase only) has no Mail/Phone transactions, so the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Premise backed by the brand's supported-transaction list

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-033332`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C4 (30-11): Opened TD-TC-033332.json: the negative objective is the omitted Segment 100 (only Segment 111 is sent); the missing Terminal Identifier follows from that intended omission (precedent).<br><br>**Conclusion:** Do not infer a different generated terminal from an omitted segment<br><br>**Recorded review:** `fb24c75b`; **REJECTED**; confidence `high`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/paypoint_check/PayPoint_Check_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-033332** (BR53_TS2_TC2)<br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contactless Chip Purchase/Capture required Standard Message Data Segment omitted → declined"*<br>**Goal:** required segment 100 Standard Message Data Segment omitted<br>**File:** `TD-TC-033332.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `Segment 100 deliberately omitted; no TerminalIdentifier` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-033332.json: the negative objective is the omitted Segment 100 (only Segment 111 is sent); the missing Terminal Identifier follows from that intended omission (precedent).<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** Do not infer a different generated terminal from an omitted segment

</td>
</tr>
</tbody>
</table>
