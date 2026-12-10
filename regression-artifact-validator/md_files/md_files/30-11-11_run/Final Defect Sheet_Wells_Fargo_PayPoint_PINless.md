# Run Set 30-11-2026: Defect Sheet (Wells Fargo PayPoint PINless, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl>) (279 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data>) (383 files)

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

**Main:** `atl105-full-generated-421d64a997`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `wells_fargo_paypoint_pinless_debit:main:20261201-160635-d2e957` (status `finalized`)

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

**Main:** [Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md>) · easy-read: [Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md>)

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

11-26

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

27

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (16 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

11-26

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (1 results)

</td>
<td align="left" valign="top">

27

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

6 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 2 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `wells_fargo_paypoint_pinless_debit@20261201-160635-d2e957`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**63 TCs** (Main)<br>TC-030333 → TD-TC-030333.step1.purchase.json, TD-TC-030333.step2.timeout-reversal.json<br>TC-030337 → TD-TC-030337.step1.purchase.json, TD-TC-030337.step2.timeout-reversal.json<br>TC-030338 → TD-TC-030338.step1.purchase.json, TD-TC-030338.step2.timeout-reversal.json, TD-TC-030338.step3.timeout-reversal.json<br>TC-030339 → TD-TC-030339.step1.purchase.json, TD-TC-030339.step2.timeout-reversal.json<br>TC-030340 → TD-TC-030340.step1.purchase.json, TD-TC-030340.step2.timeout-reversal.json<br>TC-030341 → TD-TC-030341.step1.purchase.json, TD-TC-030341.step2.timeout-reversal.json<br>TC-030342 → TD-TC-030342.step1.purchase.json, TD-TC-030342.step2.timeout-reversal.json, TD-TC-030342.step3.timeout-reversal.json, TD-TC-030342.step4.timeout-reversal.json<br>TC-030364 → TD-TC-030364.step1.purchase.json, TD-TC-030364.step2.timeout-reversal.json<br>TC-030365 → TD-TC-030365.step1.purchase.json, TD-TC-030365.step2.timeout-reversal.json<br>TC-030370 → TD-TC-030370.step1.purchase.json, TD-TC-030370.step2.timeout-reversal.json<br>TC-030371 → TD-TC-030371.step1.purchase.json, TD-TC-030371.step2.timeout-reversal.json, TD-TC-030371.step3.timeout-reversal.json<br>TC-030372 → TD-TC-030372.step1.purchase.json, TD-TC-030372.step2.timeout-reversal.json<br>TC-030373 → TD-TC-030373.step1.purchase.json, TD-TC-030373.step2.timeout-reversal.json<br>TC-030374 → TD-TC-030374.step1.purchase.json, TD-TC-030374.step2.timeout-reversal.json<br>TC-030375 → TD-TC-030375.step1.purchase.json, TD-TC-030375.step2.timeout-reversal.json, TD-TC-030375.step3.timeout-reversal.json, TD-TC-030375.step4.timeout-reversal.json<br>TC-030394 → TD-TC-030394.step1.purchase.json, TD-TC-030394.step2.timeout-reversal.json<br>TC-030395 → TD-TC-030395.step1.purchase.json, TD-TC-030395.step2.timeout-reversal.json<br>TC-030399 → TD-TC-030399.step1.purchase.json, TD-TC-030399.step2.timeout-reversal.json<br>TC-030400 → TD-TC-030400.step1.purchase.json, TD-TC-030400.step2.timeout-reversal.json, TD-TC-030400.step3.timeout-reversal.json<br>TC-030401 → TD-TC-030401.step1.purchase.json, TD-TC-030401.step2.timeout-reversal.json<br>TC-030402 → TD-TC-030402.step1.purchase.json, TD-TC-030402.step2.timeout-reversal.json<br>TC-030403 → TD-TC-030403.step1.purchase.json, TD-TC-030403.step2.timeout-reversal.json<br>TC-030404 → TD-TC-030404.step1.purchase.json, TD-TC-030404.step2.timeout-reversal.json, TD-TC-030404.step3.timeout-reversal.json, TD-TC-030404.step4.timeout-reversal.json<br>TC-030431 → TD-TC-030431.step1.purchase.json, TD-TC-030431.step2.timeout-reversal.json<br>TC-030432 → TD-TC-030432.step1.purchase.json, TD-TC-030432.step2.timeout-reversal.json<br>TC-030436 → TD-TC-030436.step1.purchase.json, TD-TC-030436.step2.timeout-reversal.json<br>TC-030437 → TD-TC-030437.step1.purchase.json, TD-TC-030437.step2.timeout-reversal.json, TD-TC-030437.step3.timeout-reversal.json<br>TC-030438 → TD-TC-030438.step1.purchase.json, TD-TC-030438.step2.timeout-reversal.json<br>TC-030439 → TD-TC-030439.step1.purchase.json, TD-TC-030439.step2.timeout-reversal.json<br>TC-030440 → TD-TC-030440.step1.purchase.json, TD-TC-030440.step2.timeout-reversal.json<br>TC-030441 → TD-TC-030441.step1.purchase.json, TD-TC-030441.step2.timeout-reversal.json, TD-TC-030441.step3.timeout-reversal.json, TD-TC-030441.step4.timeout-reversal.json<br>TC-030459 → TD-TC-030459.step1.purchase.json, TD-TC-030459.step2.timeout-reversal.json<br>TC-030460 → TD-TC-030460.step1.purchase.json, TD-TC-030460.step2.timeout-reversal.json<br>TC-030464 → TD-TC-030464.step1.purchase.json, TD-TC-030464.step2.timeout-reversal.json<br>TC-030465 → TD-TC-030465.step1.purchase.json, TD-TC-030465.step2.timeout-reversal.json, TD-TC-030465.step3.timeout-reversal.json<br>TC-030466 → TD-TC-030466.step1.purchase.json, TD-TC-030466.step2.timeout-reversal.json<br>TC-030467 → TD-TC-030467.step1.purchase.json, TD-TC-030467.step2.timeout-reversal.json<br>TC-030468 → TD-TC-030468.step1.purchase.json, TD-TC-030468.step2.timeout-reversal.json<br>TC-030469 → TD-TC-030469.step1.purchase.json, TD-TC-030469.step2.timeout-reversal.json, TD-TC-030469.step3.timeout-reversal.json, TD-TC-030469.step4.timeout-reversal.json<br>TC-030487 → TD-TC-030487.step1.purchase.json, TD-TC-030487.step2.timeout-reversal.json<br>TC-030488 → TD-TC-030488.step1.purchase.json, TD-TC-030488.step2.timeout-reversal.json<br>TC-030492 → TD-TC-030492.step1.purchase.json, TD-TC-030492.step2.timeout-reversal.json<br>TC-030493 → TD-TC-030493.step1.purchase.json, TD-TC-030493.step2.timeout-reversal.json, TD-TC-030493.step3.timeout-reversal.json<br>TC-030494 → TD-TC-030494.step1.purchase.json, TD-TC-030494.step2.timeout-reversal.json<br>TC-030495 → TD-TC-030495.step1.purchase.json, TD-TC-030495.step2.timeout-reversal.json<br>TC-030496 → TD-TC-030496.step1.purchase.json, TD-TC-030496.step2.timeout-reversal.json<br>TC-030497 → TD-TC-030497.step1.purchase.json, TD-TC-030497.step2.timeout-reversal.json, TD-TC-030497.step3.timeout-reversal.json, TD-TC-030497.step4.timeout-reversal.json<br>TC-030515 → TD-TC-030515.step1.purchase.json, TD-TC-030515.step2.timeout-reversal.json<br>TC-030516 → TD-TC-030516.step1.purchase.json, TD-TC-030516.step2.timeout-reversal.json<br>TC-030519 → TD-TC-030519.step1.purchase.json, TD-TC-030519.step2.timeout-reversal.json<br>TC-030520 → TD-TC-030520.step1.purchase.json, TD-TC-030520.step2.timeout-reversal.json, TD-TC-030520.step3.timeout-reversal.json<br>TC-030521 → TD-TC-030521.step1.purchase.json, TD-TC-030521.step2.timeout-reversal.json<br>TC-030522 → TD-TC-030522.step1.purchase.json, TD-TC-030522.step2.timeout-reversal.json<br>TC-030523 → TD-TC-030523.step1.purchase.json, TD-TC-030523.step2.timeout-reversal.json<br>TC-030524 → TD-TC-030524.step1.purchase.json, TD-TC-030524.step2.timeout-reversal.json, TD-TC-030524.step3.timeout-reversal.json, TD-TC-030524.step4.timeout-reversal.json<br>TC-030543 → TD-TC-030543.step1.purchase.json, TD-TC-030543.step2.timeout-reversal.json<br>TC-030544 → TD-TC-030544.step1.purchase.json, TD-TC-030544.step2.timeout-reversal.json<br>TC-030548 → TD-TC-030548.step1.purchase.json, TD-TC-030548.step2.timeout-reversal.json<br>TC-030549 → TD-TC-030549.step1.purchase.json, TD-TC-030549.step2.timeout-reversal.json, TD-TC-030549.step3.timeout-reversal.json<br>TC-030550 → TD-TC-030550.step1.purchase.json, TD-TC-030550.step2.timeout-reversal.json<br>TC-030551 → TD-TC-030551.step1.purchase.json, TD-TC-030551.step2.timeout-reversal.json<br>TC-030552 → TD-TC-030552.step1.purchase.json, TD-TC-030552.step2.timeout-reversal.json<br>TC-030553 → TD-TC-030553.step1.purchase.json, TD-TC-030553.step2.timeout-reversal.json, TD-TC-030553.step3.timeout-reversal.json, TD-TC-030553.step4.timeout-reversal.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>**What the checker reports:** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0529' (May 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2905'; the file repeats '0529', which read as YYMM is month '29' - not a valid month.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030332.<br><br>**Fix:** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0529 → 2905).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030333** (BR45_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030333.step1.purchase.json`, `TD-TC-030333.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030333.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560980431224553`**<br>• **Card Discretionary Block Data** = **`0529`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-030333.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560980431224553`**<br>• **Card Discretionary Block Data** = **`0529`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** Step 2 is a timeout reversal of step 1, a keyed card whose expiry is MMYY '0529' (May 2029). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '2905'; the file repeats '0529', which read as YYMM is month '29' - not a valid month. ⚠️<br>• **Actual** = `0529` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = `2905` - the expiry as YYMM (the original's MMYY `0529` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** A value that meets: Follow-on transaction: expiry as YYMM only (original MMYY 0529 → 2905).<br><br>**Check by hand:** step 2, [TD-TC-030333.step2.timeout-reversal.json line 15](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step2.timeout-reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**19 TCs** (Main)<br>TC-030381 → TD-TC-030381.json<br>TC-030409 → TD-TC-030409.json<br>TC-030414 → TD-TC-030414.json<br>TC-030416 → TD-TC-030416.json<br>TC-030418 → TD-TC-030418.json<br>TC-030446 → TD-TC-030446.json<br>TC-030474 → TD-TC-030474.json<br>TC-030502 → TD-TC-030502.json<br>TC-030529 → TD-TC-030529.json<br>TC-030558 → TD-TC-030558.json<br>TC-030563 → TD-TC-030563.json<br>TC-030567 → TD-TC-030567.json<br>TC-030570 → TD-TC-030570.json<br>TC-030573 → TD-TC-030573.json<br>TC-030576 → TD-TC-030576.json<br>TC-030579 → TD-TC-030579.json<br>TC-030582 → TD-TC-030582.json<br>TC-030585 → TD-TC-030585.json<br>TC-030625 → TD-TC-030625.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030350.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030381** (BR45_TS2_TC32)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-030381.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `083`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5183931961033226`**<br>• **Card Discretionary Block Data** = **`290220194585089`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303811`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`071`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030381.json line 10](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030381.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**6 TCs** (Main)<br>TC-030515 → TD-TC-030515.step1.purchase.json, TD-TC-030515.step2.timeout-reversal.json<br>TC-030516 → TD-TC-030516.step1.purchase.json, TD-TC-030516.step2.timeout-reversal.json<br>TC-030520 → TD-TC-030520.step1.purchase.json, TD-TC-030520.step2.timeout-reversal.json, TD-TC-030520.step3.timeout-reversal.json<br>TC-030521 → TD-TC-030521.step1.purchase.json, TD-TC-030521.step2.timeout-reversal.json<br>TC-030529 → TD-TC-030529.json<br>TC-030582 → TD-TC-030582.json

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
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030515** (BR45_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030515.step1.purchase.json`, `TD-TC-030515.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030515.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5533177399148429`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`305151`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-030515.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5533177399148429`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-030515.step1.purchase.json line 27](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030515.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**54 TCs** (Main)<br>TC-030333 → TD-TC-030333.step1.purchase.json, TD-TC-030333.step2.timeout-reversal.json<br>TC-030337 → TD-TC-030337.step1.purchase.json, TD-TC-030337.step2.timeout-reversal.json<br>TC-030338 → TD-TC-030338.step1.purchase.json, TD-TC-030338.step2.timeout-reversal.json, TD-TC-030338.step3.timeout-reversal.json<br>TC-030339 → TD-TC-030339.step1.purchase.json, TD-TC-030339.step2.timeout-reversal.json<br>TC-030340 → TD-TC-030340.step1.purchase.json, TD-TC-030340.step2.timeout-reversal.json<br>TC-030341 → TD-TC-030341.step1.purchase.json, TD-TC-030341.step2.timeout-reversal.json<br>TC-030342 → TD-TC-030342.step1.purchase.json, TD-TC-030342.step2.timeout-reversal.json, TD-TC-030342.step3.timeout-reversal.json, TD-TC-030342.step4.timeout-reversal.json<br>TC-030343 → TD-TC-030343.step1.purchase.json, TD-TC-030343.step2.totals.json<br>TC-030364 → TD-TC-030364.step1.purchase.json, TD-TC-030364.step2.timeout-reversal.json<br>TC-030365 → TD-TC-030365.step1.purchase.json, TD-TC-030365.step2.timeout-reversal.json<br>TC-030370 → TD-TC-030370.step1.purchase.json, TD-TC-030370.step2.timeout-reversal.json<br>TC-030371 → TD-TC-030371.step1.purchase.json, TD-TC-030371.step2.timeout-reversal.json, TD-TC-030371.step3.timeout-reversal.json<br>TC-030372 → TD-TC-030372.step1.purchase.json, TD-TC-030372.step2.timeout-reversal.json<br>TC-030373 → TD-TC-030373.step1.purchase.json, TD-TC-030373.step2.timeout-reversal.json<br>TC-030374 → TD-TC-030374.step1.purchase.json, TD-TC-030374.step2.timeout-reversal.json<br>TC-030375 → TD-TC-030375.step1.purchase.json, TD-TC-030375.step2.timeout-reversal.json, TD-TC-030375.step3.timeout-reversal.json, TD-TC-030375.step4.timeout-reversal.json<br>TC-030376 → TD-TC-030376.step1.purchase.json, TD-TC-030376.step2.totals.json<br>TC-030394 → TD-TC-030394.step1.purchase.json, TD-TC-030394.step2.timeout-reversal.json<br>TC-030395 → TD-TC-030395.step1.purchase.json, TD-TC-030395.step2.timeout-reversal.json<br>TC-030399 → TD-TC-030399.step1.purchase.json, TD-TC-030399.step2.timeout-reversal.json<br>TC-030400 → TD-TC-030400.step1.purchase.json, TD-TC-030400.step2.timeout-reversal.json, TD-TC-030400.step3.timeout-reversal.json<br>TC-030401 → TD-TC-030401.step1.purchase.json, TD-TC-030401.step2.timeout-reversal.json<br>TC-030402 → TD-TC-030402.step1.purchase.json, TD-TC-030402.step2.timeout-reversal.json<br>TC-030403 → TD-TC-030403.step1.purchase.json, TD-TC-030403.step2.timeout-reversal.json<br>TC-030404 → TD-TC-030404.step1.purchase.json, TD-TC-030404.step2.timeout-reversal.json, TD-TC-030404.step3.timeout-reversal.json, TD-TC-030404.step4.timeout-reversal.json<br>TC-030405 → TD-TC-030405.step1.purchase.json, TD-TC-030405.step2.totals.json<br>TC-030431 → TD-TC-030431.step1.purchase.json, TD-TC-030431.step2.timeout-reversal.json<br>TC-030432 → TD-TC-030432.step1.purchase.json, TD-TC-030432.step2.timeout-reversal.json<br>TC-030436 → TD-TC-030436.step1.purchase.json, TD-TC-030436.step2.timeout-reversal.json<br>TC-030437 → TD-TC-030437.step1.purchase.json, TD-TC-030437.step2.timeout-reversal.json, TD-TC-030437.step3.timeout-reversal.json<br>TC-030438 → TD-TC-030438.step1.purchase.json, TD-TC-030438.step2.timeout-reversal.json<br>TC-030439 → TD-TC-030439.step1.purchase.json, TD-TC-030439.step2.timeout-reversal.json<br>TC-030440 → TD-TC-030440.step1.purchase.json, TD-TC-030440.step2.timeout-reversal.json<br>TC-030441 → TD-TC-030441.step1.purchase.json, TD-TC-030441.step2.timeout-reversal.json, TD-TC-030441.step3.timeout-reversal.json, TD-TC-030441.step4.timeout-reversal.json<br>TC-030442 → TD-TC-030442.step1.purchase.json, TD-TC-030442.step2.totals.json<br>TC-030543 → TD-TC-030543.step1.purchase.json, TD-TC-030543.step2.timeout-reversal.json<br>TC-030544 → TD-TC-030544.step1.purchase.json, TD-TC-030544.step2.timeout-reversal.json<br>TC-030548 → TD-TC-030548.step1.purchase.json, TD-TC-030548.step2.timeout-reversal.json<br>TC-030549 → TD-TC-030549.step1.purchase.json, TD-TC-030549.step2.timeout-reversal.json, TD-TC-030549.step3.timeout-reversal.json<br>TC-030550 → TD-TC-030550.step1.purchase.json, TD-TC-030550.step2.timeout-reversal.json<br>TC-030551 → TD-TC-030551.step1.purchase.json, TD-TC-030551.step2.timeout-reversal.json<br>TC-030552 → TD-TC-030552.step1.purchase.json, TD-TC-030552.step2.timeout-reversal.json<br>TC-030553 → TD-TC-030553.step1.purchase.json, TD-TC-030553.step2.timeout-reversal.json, TD-TC-030553.step3.timeout-reversal.json, TD-TC-030553.step4.timeout-reversal.json<br>TC-030554 → TD-TC-030554.step1.purchase.json, TD-TC-030554.step2.totals.json<br>TC-030561 → TD-TC-030561.step1.return.json, TD-TC-030561.step2.totals.json<br>TC-030565 → TD-TC-030565.step1.return.json, TD-TC-030565.step2.totals.json<br>TC-030569 → TD-TC-030569.step1.return.json, TD-TC-030569.step2.totals.json<br>TC-030572 → TD-TC-030572.step1.return.json, TD-TC-030572.step2.totals.json<br>TC-030584 → TD-TC-030584.step1.return.json, TD-TC-030584.step2.totals.json<br>TC-030616 → TD-TC-030616.json<br>TC-030617 → TD-TC-030617.json<br>TC-030618 → TD-TC-030618.json<br>TC-030621 → TD-TC-030621.json<br>TC-030622 → TD-TC-030622.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card read from the chip or stripe, but the card data is only an MMYY expiry)<br>`D-13`

</td>
<td align="left" valign="top">

**Card read from the chip or stripe, but the card data is only an MMYY expiry.**<br><br>**What the checker reports:** '0529' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030332.<br><br>**Fix:** A value that meets: AN, variable length 51.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number is considered the data before the = character, and Card Discretionary Block Data is considered the data after the = character." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31), Element 12 Card Discretionary Block Data (Chapter 13): "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**ELEM-A-RULE-010** (compendium p.79): "Track 2 swipe → data between sentinels split at =: before → Account Number, after → Card Discretionary Block Data; = replaces Field Separator. p13-24, p13-31" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=79>)<br>
**ELEM-A-RULE-036** (compendium p.80): "Manually keyed card → expiration date MMYY in No. 12; a value must be sent for all authorizations even for expired cards. p13-32" - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=80>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030333** (BR45_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030333.step1.purchase.json`, `TD-TC-030333.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030333.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560980431224553`**<br>• **Card Discretionary Block Data** = **`0529`** ⚠️<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-030333.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560980431224553`**<br>• **Card Discretionary Block Data** = **`0529`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303331`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0529' does not start with an expiry (YYMM) and a 3-digit service code, as Track 2 data does. ⚠️<br>• **Actual** = `0529` ⚠️<br>• **Expected** = `CardDiscretionaryBlockData` = the card's Track 2 data after the '=' (expiry YYMM + 3-digit service code + discretionary data) from the client's test card - or a keyed entry mode if only the expiry is known.<br><br>**Corrected version.** A value that meets: AN, variable length 51.<br><br>**Check by hand:** step 1, [TD-TC-030333.step1.purchase.json line 15](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030333.step1.purchase.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**172 TCs** (Main)<br>TC-030321 → TD-TC-030321.json<br>TC-030322 → TD-TC-030322.json<br>TC-030323 → TD-TC-030323.json<br>TC-030324 → TD-TC-030324.json<br>TC-030325 → TD-TC-030325.json<br>TC-030326 → TD-TC-030326.json<br>TC-030327 → TD-TC-030327.json<br>TC-030328 → TD-TC-030328.json<br>TC-030329 → TD-TC-030329.json<br>TC-030330 → TD-TC-030330.json<br>TC-030331 → TD-TC-030331.json<br>TC-030334 → TD-TC-030334.json<br>TC-030335 → TD-TC-030335.json<br>TC-030336 → TD-TC-030336.json<br>TC-030344 → TD-TC-030344.json<br>TC-030345 → TD-TC-030345.json<br>TC-030346 → TD-TC-030346.json<br>TC-030347 → TD-TC-030347.json<br>TC-030348 → TD-TC-030348.json<br>TC-030349 → TD-TC-030349.json<br>TC-030351 → TD-TC-030351.json<br>TC-030352 → TD-TC-030352.json<br>TC-030353 → TD-TC-030353.json<br>TC-030354 → TD-TC-030354.json<br>TC-030355 → TD-TC-030355.json<br>TC-030356 → TD-TC-030356.json<br>TC-030357 → TD-TC-030357.json<br>TC-030358 → TD-TC-030358.json<br>TC-030359 → TD-TC-030359.json<br>TC-030360 → TD-TC-030360.json<br>TC-030361 → TD-TC-030361.json<br>TC-030362 → TD-TC-030362.json<br>TC-030363 → TD-TC-030363.json<br>TC-030366 → TD-TC-030366.json<br>TC-030367 → TD-TC-030367.json<br>TC-030368 → TD-TC-030368.json<br>TC-030369 → TD-TC-030369.json<br>TC-030377 → TD-TC-030377.json<br>TC-030378 → TD-TC-030378.json<br>TC-030379 → TD-TC-030379.json<br>TC-030380 → TD-TC-030380.json<br>TC-030382 → TD-TC-030382.json<br>TC-030383 → TD-TC-030383.json<br>TC-030385 → TD-TC-030385.json<br>TC-030386 → TD-TC-030386.json<br>TC-030387 → TD-TC-030387.json<br>TC-030388 → TD-TC-030388.json<br>TC-030390 → TD-TC-030390.json<br>TC-030391 → TD-TC-030391.json<br>TC-030392 → TD-TC-030392.json<br>TC-030393 → TD-TC-030393.json<br>TC-030396 → TD-TC-030396.json<br>TC-030398 → TD-TC-030398.json<br>TC-030406 → TD-TC-030406.json<br>TC-030407 → TD-TC-030407.json<br>TC-030408 → TD-TC-030408.json<br>TC-030411 → TD-TC-030411.json<br>TC-030412 → TD-TC-030412.json<br>TC-030413 → TD-TC-030413.json<br>TC-030415 → TD-TC-030415.json<br>TC-030417 → TD-TC-030417.json<br>TC-030419 → TD-TC-030419.json<br>TC-030420 → TD-TC-030420.json<br>TC-030422 → TD-TC-030422.json<br>TC-030423 → TD-TC-030423.json<br>TC-030424 → TD-TC-030424.json<br>TC-030425 → TD-TC-030425.json<br>TC-030427 → TD-TC-030427.json<br>TC-030428 → TD-TC-030428.json<br>TC-030429 → TD-TC-030429.json<br>TC-030430 → TD-TC-030430.json<br>TC-030433 → TD-TC-030433.json<br>TC-030435 → TD-TC-030435.json<br>TC-030443 → TD-TC-030443.json<br>TC-030444 → TD-TC-030444.json<br>TC-030445 → TD-TC-030445.json<br>TC-030448 → TD-TC-030448.json<br>TC-030450 → TD-TC-030450.json<br>TC-030451 → TD-TC-030451.json<br>TC-030452 → TD-TC-030452.json<br>TC-030453 → TD-TC-030453.json<br>TC-030455 → TD-TC-030455.json<br>TC-030456 → TD-TC-030456.json<br>TC-030457 → TD-TC-030457.json<br>TC-030458 → TD-TC-030458.json<br>TC-030461 → TD-TC-030461.json<br>TC-030463 → TD-TC-030463.json<br>TC-030471 → TD-TC-030471.json<br>TC-030472 → TD-TC-030472.json<br>TC-030473 → TD-TC-030473.json<br>TC-030476 → TD-TC-030476.json<br>TC-030478 → TD-TC-030478.json<br>TC-030479 → TD-TC-030479.json<br>TC-030480 → TD-TC-030480.json<br>TC-030481 → TD-TC-030481.json<br>TC-030483 → TD-TC-030483.json<br>TC-030484 → TD-TC-030484.json<br>TC-030485 → TD-TC-030485.json<br>TC-030486 → TD-TC-030486.json<br>TC-030489 → TD-TC-030489.json<br>TC-030491 → TD-TC-030491.json<br>TC-030499 → TD-TC-030499.json<br>TC-030500 → TD-TC-030500.json<br>TC-030501 → TD-TC-030501.json<br>TC-030504 → TD-TC-030504.json<br>TC-030506 → TD-TC-030506.json<br>TC-030507 → TD-TC-030507.json<br>TC-030508 → TD-TC-030508.json<br>TC-030509 → TD-TC-030509.json<br>TC-030511 → TD-TC-030511.json<br>TC-030512 → TD-TC-030512.json<br>TC-030513 → TD-TC-030513.json<br>TC-030514 → TD-TC-030514.json<br>TC-030517 → TD-TC-030517.json<br>TC-030518 → TD-TC-030518.json<br>TC-030526 → TD-TC-030526.json<br>TC-030527 → TD-TC-030527.json<br>TC-030531 → TD-TC-030531.json<br>TC-030532 → TD-TC-030532.json<br>TC-030534 → TD-TC-030534.json<br>TC-030535 → TD-TC-030535.json<br>TC-030536 → TD-TC-030536.json<br>TC-030537 → TD-TC-030537.json<br>TC-030539 → TD-TC-030539.json<br>TC-030540 → TD-TC-030540.json<br>TC-030541 → TD-TC-030541.json<br>TC-030542 → TD-TC-030542.json<br>TC-030545 → TD-TC-030545.json<br>TC-030547 → TD-TC-030547.json<br>TC-030555 → TD-TC-030555.json<br>TC-030556 → TD-TC-030556.json<br>TC-030557 → TD-TC-030557.json<br>TC-030560 → TD-TC-030560.json<br>TC-030562 → TD-TC-030562.json<br>TC-030564 → TD-TC-030564.json<br>TC-030566 → TD-TC-030566.json<br>TC-030568 → TD-TC-030568.json<br>TC-030571 → TD-TC-030571.json<br>TC-030574 → TD-TC-030574.json<br>TC-030577 → TD-TC-030577.json<br>TC-030580 → TD-TC-030580.json<br>TC-030583 → TD-TC-030583.json<br>TC-030586 → TD-TC-030586.json<br>TC-030587 → TD-TC-030587.json<br>TC-030588 → TD-TC-030588.json<br>TC-030589 → TD-TC-030589.json<br>TC-030590 → TD-TC-030590.json<br>TC-030591 → TD-TC-030591.json<br>TC-030592 → TD-TC-030592.json<br>TC-030593 → TD-TC-030593.json<br>TC-030594 → TD-TC-030594.json<br>TC-030595 → TD-TC-030595.json<br>TC-030596 → TD-TC-030596.json<br>TC-030597 → TD-TC-030597.json<br>TC-030598 → TD-TC-030598.json<br>TC-030599 → TD-TC-030599.json<br>TC-030600 → TD-TC-030600.json<br>TC-030601 → TD-TC-030601.json<br>TC-030602 → TD-TC-030602.json<br>TC-030603 → TD-TC-030603.json<br>TC-030604 → TD-TC-030604.json<br>TC-030605 → TD-TC-030605.json<br>TC-030606 → TD-TC-030606.json<br>TC-030607 → TD-TC-030607.json<br>TC-030608 → TD-TC-030608.json<br>TC-030609 → TD-TC-030609.json<br>TC-030610 → TD-TC-030610.json<br>TC-030611 → TD-TC-030611.json<br>TC-030612 → TD-TC-030612.json<br>TC-030613 → TD-TC-030613.json<br>TC-030614 → TD-TC-030614.json<br>TC-030615 → TD-TC-030615.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0001' has Card Type '001', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030320.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030321** (BR45_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-030321.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001` ⚠️<br>• **Account Number** = **`5567606155365727`**<br>• **Card Discretionary Block Data** = **`32052015487174275512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0001' has Card Type '001', not 020 (Credit). ⚠️<br>• **Actual** = `0001` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '001' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-030321.json line 10](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030321.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 TCs** (Main)<br>TC-030504 → TD-TC-030504.json<br>TC-030506 → TD-TC-030506.json<br>TC-030507 → TD-TC-030507.json<br>TC-030508 → TD-TC-030508.json<br>TC-030509 → TD-TC-030509.json<br>TC-030511 → TD-TC-030511.json<br>TC-030512 → TD-TC-030512.json<br>TC-030513 → TD-TC-030513.json<br>TC-030514 → TD-TC-030514.json<br>TC-030517 → TD-TC-030517.json<br>TC-030518 → TD-TC-030518.json<br>TC-030519 → TD-TC-030519.step1.purchase.json, TD-TC-030519.step2.timeout-reversal.json<br>TC-030522 → TD-TC-030522.step1.purchase.json, TD-TC-030522.step2.timeout-reversal.json<br>TC-030523 → TD-TC-030523.step1.purchase.json, TD-TC-030523.step2.timeout-reversal.json<br>TC-030524 → TD-TC-030524.step1.purchase.json, TD-TC-030524.step2.timeout-reversal.json, TD-TC-030524.step3.timeout-reversal.json, TD-TC-030524.step4.timeout-reversal.json<br>TC-030525 → TD-TC-030525.step1.purchase.json, TD-TC-030525.step2.totals.json<br>TC-030526 → TD-TC-030526.json<br>TC-030527 → TD-TC-030527.json<br>TC-030531 → TD-TC-030531.json<br>TC-030580 → TD-TC-030580.json<br>TC-030581 → TD-TC-030581.step1.return.json, TD-TC-030581.step2.totals.json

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
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5560834572533829`**<br>• **Card Discretionary Block Data** = **`0532`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`305041`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-030504.json line 58](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030504.json#L58>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs** (Main)<br>TC-030415 → TD-TC-030415.json<br>TC-030417 → TD-TC-030417.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030415** (BR45_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-030415.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `072`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `001`<br>• **Account Number** = **`5532555991571083`**<br>• **Card Discretionary Block Data** = **`2703`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`304151`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `026`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`021`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The field is empty, but the Approval Number is required on a reversal. ⚠️<br>• **Actual** = `(empty)` ⚠️<br>• **Expected** = Populate Approval Number.<br><br>**Corrected version.** Populate Approval Number.<br><br>**Check by hand:** step 1, [TD-TC-030415.json line 23](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_data/TD-TC-030415.json#L23>) → Standard Message Data Segment (Segment 100) → `ApprovalNumber` - this is Element 5 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**67 TCs** (Main)<br>TC-030337 → TD-TC-030337.step1.purchase.json, TD-TC-030337.step2.timeout-reversal.json<br>TC-030338 → TD-TC-030338.step1.purchase.json, TD-TC-030338.step2.timeout-reversal.json, TD-TC-030338.step3.timeout-reversal.json<br>TC-030340 → TD-TC-030340.step1.purchase.json, TD-TC-030340.step2.timeout-reversal.json<br>TC-030341 → TD-TC-030341.step1.purchase.json, TD-TC-030341.step2.timeout-reversal.json<br>TC-030342 → TD-TC-030342.step1.purchase.json, TD-TC-030342.step2.timeout-reversal.json, TD-TC-030342.step3.timeout-reversal.json, TD-TC-030342.step4.timeout-reversal.json<br>TC-030370 → TD-TC-030370.step1.purchase.json, TD-TC-030370.step2.timeout-reversal.json<br>TC-030371 → TD-TC-030371.step1.purchase.json, TD-TC-030371.step2.timeout-reversal.json, TD-TC-030371.step3.timeout-reversal.json<br>TC-030373 → TD-TC-030373.step1.purchase.json, TD-TC-030373.step2.timeout-reversal.json<br>TC-030374 → TD-TC-030374.step1.purchase.json, TD-TC-030374.step2.timeout-reversal.json<br>TC-030375 → TD-TC-030375.step1.purchase.json, TD-TC-030375.step2.timeout-reversal.json, TD-TC-030375.step3.timeout-reversal.json, TD-TC-030375.step4.timeout-reversal.json<br>TC-030399 → TD-TC-030399.step1.purchase.json, TD-TC-030399.step2.timeout-reversal.json<br>TC-030400 → TD-TC-030400.step1.purchase.json, TD-TC-030400.step2.timeout-reversal.json, TD-TC-030400.step3.timeout-reversal.json<br>TC-030402 → TD-TC-030402.step1.purchase.json, TD-TC-030402.step2.timeout-reversal.json<br>TC-030403 → TD-TC-030403.step1.purchase.json, TD-TC-030403.step2.timeout-reversal.json<br>TC-030404 → TD-TC-030404.step1.purchase.json, TD-TC-030404.step2.timeout-reversal.json, TD-TC-030404.step3.timeout-reversal.json, TD-TC-030404.step4.timeout-reversal.json<br>TC-030417 → TD-TC-030417.json<br>TC-030419 → TD-TC-030419.json<br>TC-030436 → TD-TC-030436.step1.purchase.json, TD-TC-030436.step2.timeout-reversal.json<br>TC-030437 → TD-TC-030437.step1.purchase.json, TD-TC-030437.step2.timeout-reversal.json, TD-TC-030437.step3.timeout-reversal.json<br>TC-030439 → TD-TC-030439.step1.purchase.json, TD-TC-030439.step2.timeout-reversal.json<br>TC-030440 → TD-TC-030440.step1.purchase.json, TD-TC-030440.step2.timeout-reversal.json<br>TC-030441 → TD-TC-030441.step1.purchase.json, TD-TC-030441.step2.timeout-reversal.json, TD-TC-030441.step3.timeout-reversal.json, TD-TC-030441.step4.timeout-reversal.json<br>TC-030464 → TD-TC-030464.step1.purchase.json, TD-TC-030464.step2.timeout-reversal.json<br>TC-030465 → TD-TC-030465.step1.purchase.json, TD-TC-030465.step2.timeout-reversal.json, TD-TC-030465.step3.timeout-reversal.json<br>TC-030467 → TD-TC-030467.step1.purchase.json, TD-TC-030467.step2.timeout-reversal.json<br>TC-030468 → TD-TC-030468.step1.purchase.json, TD-TC-030468.step2.timeout-reversal.json<br>TC-030469 → TD-TC-030469.step1.purchase.json, TD-TC-030469.step2.timeout-reversal.json, TD-TC-030469.step3.timeout-reversal.json, TD-TC-030469.step4.timeout-reversal.json<br>TC-030492 → TD-TC-030492.step1.purchase.json, TD-TC-030492.step2.timeout-reversal.json<br>TC-030493 → TD-TC-030493.step1.purchase.json, TD-TC-030493.step2.timeout-reversal.json, TD-TC-030493.step3.timeout-reversal.json<br>TC-030495 → TD-TC-030495.step1.purchase.json, TD-TC-030495.step2.timeout-reversal.json<br>TC-030496 → TD-TC-030496.step1.purchase.json, TD-TC-030496.step2.timeout-reversal.json<br>TC-030497 → TD-TC-030497.step1.purchase.json, TD-TC-030497.step2.timeout-reversal.json, TD-TC-030497.step3.timeout-reversal.json, TD-TC-030497.step4.timeout-reversal.json<br>TC-030519 → TD-TC-030519.step1.purchase.json, TD-TC-030519.step2.timeout-reversal.json<br>TC-030520 → TD-TC-030520.step1.purchase.json, TD-TC-030520.step2.timeout-reversal.json, TD-TC-030520.step3.timeout-reversal.json<br>TC-030522 → TD-TC-030522.step1.purchase.json, TD-TC-030522.step2.timeout-reversal.json<br>TC-030523 → TD-TC-030523.step1.purchase.json, TD-TC-030523.step2.timeout-reversal.json<br>TC-030524 → TD-TC-030524.step1.purchase.json, TD-TC-030524.step2.timeout-reversal.json, TD-TC-030524.step3.timeout-reversal.json, TD-TC-030524.step4.timeout-reversal.json<br>TC-030548 → TD-TC-030548.step1.purchase.json, TD-TC-030548.step2.timeout-reversal.json<br>TC-030549 → TD-TC-030549.step1.purchase.json, TD-TC-030549.step2.timeout-reversal.json, TD-TC-030549.step3.timeout-reversal.json<br>TC-030551 → TD-TC-030551.step1.purchase.json, TD-TC-030551.step2.timeout-reversal.json<br>TC-030552 → TD-TC-030552.step1.purchase.json, TD-TC-030552.step2.timeout-reversal.json<br>TC-030553 → TD-TC-030553.step1.purchase.json, TD-TC-030553.step2.timeout-reversal.json, TD-TC-030553.step3.timeout-reversal.json, TD-TC-030553.step4.timeout-reversal.json<br>TC-030560 → TD-TC-030560.json<br>TC-030561 → TD-TC-030561.step1.return.json, TD-TC-030561.step2.totals.json<br>TC-030562 → TD-TC-030562.json<br>TC-030564 → TD-TC-030564.json<br>TC-030565 → TD-TC-030565.step1.return.json, TD-TC-030565.step2.totals.json<br>TC-030566 → TD-TC-030566.json<br>TC-030568 → TD-TC-030568.json<br>TC-030569 → TD-TC-030569.step1.return.json, TD-TC-030569.step2.totals.json<br>TC-030571 → TD-TC-030571.json<br>TC-030572 → TD-TC-030572.step1.return.json, TD-TC-030572.step2.totals.json<br>TC-030574 → TD-TC-030574.json<br>TC-030575 → TD-TC-030575.step1.return.json, TD-TC-030575.step2.totals.json<br>TC-030577 → TD-TC-030577.json<br>TC-030578 → TD-TC-030578.step1.return.json, TD-TC-030578.step2.totals.json<br>TC-030580 → TD-TC-030580.json<br>TC-030581 → TD-TC-030581.step1.return.json, TD-TC-030581.step2.totals.json<br>TC-030583 → TD-TC-030583.json<br>TC-030584 → TD-TC-030584.step1.return.json, TD-TC-030584.step2.totals.json<br>TC-030602 → TD-TC-030602.json<br>TC-030603 → TD-TC-030603.json<br>TC-030604 → TD-TC-030604.json<br>TC-030605 → TD-TC-030605.json<br>TC-030606 → TD-TC-030606.json<br>TC-030607 → TD-TC-030607.json<br>TC-030608 → TD-TC-030608.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-030415.<br><br>**Fix:** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030337** (BR45_TS1_TC20)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]"*<br>**Goal:** Valid flow: Purchase/Capture → Time-out Reversal<br>**File:** `TD-TC-030337.step1.purchase.json`, `TD-TC-030337.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-030337.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `020`<br>• **Account Number** = **`5560834882547097`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-030337.step2.timeout-reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`072`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `Z` + `020`<br>• **Account Number** = **`5560834882547097`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303371`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** The test case accepts any of 0 = Approved - Purchase/Capture; 2 = Approved - Authorization only for the timeout reversal step. Element 83 has a separate approval code for each kind of transaction, so the test should state the one code BUYPASS returns. ⚠️<br>• **Actual** = `expected_response.response_code (step 2)` = `null` ⚠️<br>• **Expected** = State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the one expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 18](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L18>)) → `expected_response.response_code (step 2)`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**31 TCs** (Main)<br>TC-030321 → TD-TC-030321.json<br>TC-030327 → TD-TC-030327.json<br>TC-030328 → TD-TC-030328.json<br>TC-030334 → TD-TC-030334.json<br>TC-030353 → TD-TC-030353.json<br>TC-030359 → TD-TC-030359.json<br>TC-030360 → TD-TC-030360.json<br>TC-030366 → TD-TC-030366.json<br>TC-030383 → TD-TC-030383.json<br>TC-030390 → TD-TC-030390.json<br>TC-030396 → TD-TC-030396.json<br>TC-030420 → TD-TC-030420.json<br>TC-030427 → TD-TC-030427.json<br>TC-030433 → TD-TC-030433.json<br>TC-030448 → TD-TC-030448.json<br>TC-030455 → TD-TC-030455.json<br>TC-030461 → TD-TC-030461.json<br>TC-030476 → TD-TC-030476.json<br>TC-030483 → TD-TC-030483.json<br>TC-030489 → TD-TC-030489.json<br>TC-030504 → TD-TC-030504.json<br>TC-030511 → TD-TC-030511.json<br>TC-030517 → TD-TC-030517.json<br>TC-030532 → TD-TC-030532.json<br>TC-030539 → TD-TC-030539.json<br>TC-030545 → TD-TC-030545.json<br>TC-030616 → TD-TC-030616.json<br>TC-030617 → TD-TC-030617.json<br>TC-030618 → TD-TC-030618.json<br>TC-030621 → TD-TC-030621.json<br>TC-030622 → TD-TC-030622.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030321** (BR45_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-030321.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`05`** (Segments 100, 101, 102, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5567606155365727`**<br>• **Card Discretionary Block Data** = **`32052015487174275512`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`303211`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 6: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-030625 → TD-TC-030625.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030625** (BR45_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.96 requires it<br>**File:** `TD-TC-030625.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`04`** (Segments 100, 101, 102, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `088`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `001`<br>• **Account Number** = **`5561060591291939`**<br>• **Card Discretionary Block Data** = **`32092010852513558412`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`306251`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Fleet Data Segment (Segment 101), Length `035`.**<br>• **Odometer** = **`0128345`**<br>• **Vehicle Number** = **`0042`**<br><br>**Step 4: Product Code Data Segment (Segment 102), Length `029`.**<br>• **Service Level** = **`F`**<br>• **Number of Products** = **`01`**<br>• **Product Code** = **`400`**<br>• **Unit of Measure** = **`U`**<br>• **Quantity** = **`01`**<br>• **Unit Price** = **`21500`**<br>• **Product Amount** = **`1500`**<br><br>**Step 5: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.96 (printed 10-17) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.96 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 279](<../../../../30_11_11_full_run/wells_fargo_paypoint_pinless_debit/test_cases/test_cases.jsonl#L279>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**Main**<br>`TC-030320`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Segment 102 / Segment 111 Table 078.**<br><br>Worklist main A1 (30-11): opened TC-030320, TC-030321, TC-030322; a non-fuel product 400 is sent in DS 102 without Table 078 on a PINless debit test with card type 001 (BUYPASS fleet); the rule says 'especially' MC Enhanced Fleet and does not decide whether Table 078 is needed here.<br><br>**Action:** Table 078 sub-table 14 for Non-Fuel products (especially MasterCard Enhanced Fleet EMV)<br><br>**Recorded review:** `a604585f`; **NEEDS_SME**; confidence `medium`; rules read: ELEM-B-RULE-140<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030320** (BR45_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030320.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 102 / Segment 111 Table 078`<br><br>**Step 2: What the test data sends / setup.** `TC-030320, TC-030321, TC-030322: Segment 102 Product Code 400 (General merchandise, non-fuel), no Table 078; card type 001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A1 (30-11): opened TC-030320, TC-030321, TC-030322; a non-fuel product 400 is sent in DS 102 without Table 078 on a PINless debit test with card type 001 (BUYPASS fleet); the rule says 'especially' MC Enhanced Fleet and does not decide whether Table 078 is needed here. ⚠️<br><br>**Step 4: Action.** Table 078 sub-table 14 for Non-Fuel products (especially MasterCard Enhanced Fleet EMV)

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A8 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `c14a197a`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A9 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `f1d05722`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A10 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `05546959`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A11 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `ad8fce22`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A11 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A12 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `03f9e70b`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A12 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A13 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `176baf22`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A13 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information (Appendix K).**<br><br>Worklist main A14 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02).<br><br>**Action:** response-side table behaviour<br><br>**Recorded review:** `8b91fe47`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information (Appendix K)`<br><br>**Step 2: What the test data sends / setup.** `TC-030504, TC-030506, TC-030507: request Table 049 D=021C (sub-table 02 only)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A14 (30-11): opened TC-030504, TC-030506, TC-030507; the rule governs data returned in the response, which a request cannot certify (request sends only I-049 sub-table 02). ⚠️<br><br>**Step 4: Action.** response-side table behaviour

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-030332`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Follow-on step sends the keyed card's MMYY expiry instead of YYMM.**<br><br>Worklist main C1 (30-11): opened TC-030332; the Time-out Reversal repeats the chip-read original's expiry-only value; the YYMM follow-on basis is Section 10.1.8.2 of the credit chapter (G-09) and the original is not keyed, so whether a PINless debit TOR must swap it is not decided.<br><br>**Action:** 2811 (validator)<br><br>**Recorded review:** `3168051c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030332** (BR45_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030332.step1.purchase.json`, `TD-TC-030332.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 2 TOR)`<br><br>**Step 2: What the test data sends / setup.** `1128` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C1 (30-11): opened TC-030332; the Time-out Reversal repeats the chip-read original's expiry-only value; the YYMM follow-on basis is Section 10.1.8.2 of the credit chapter (G-09) and the original is not keyed, so whether a PINless debit TOR must swap it is not decided. ⚠️<br><br>**Step 4: Action.** 2811 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-030350`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TC-030350; card type 001 is 'BUYPASS fleet' (Appendix E-2b) on a PINless debit test, which looks wrong, but no compendium rule states the card type for PINless POS Debit, so the expected 020 is not decided.<br><br>**Action:** 020 (validator)<br><br>**Recorded review:** `86a8e4d9`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030350** (BR45_TS1_TC33)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** Response / oracle check: Purchase/Capture → declined (issuer decline)<br>**File:** `TD-TC-030350.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TC-030350; card type 001 is 'BUYPASS fleet' (Appendix E-2b) on a PINless debit test, which looks wrong, but no compendium rule states the card type for PINless POS Debit, so the expected 020 is not decided. ⚠️<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-030332`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Card read from the chip / stripe, but Card Discretionary Block Data holds only an MMYY expiry instead of the Track 2 data after the '='.**<br><br>Worklist main C3 (30-11): opened TC-030332; chip-read entry mode 05 with expiry-only card data (precedent: D-13 expiry-only on chip/stripe tests NEEDS_SME).<br><br>**Action:** Track 2 data after '=' or a keyed entry mode<br><br>**Recorded review:** `23f8f6c2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030332** (BR45_TS1_TC15)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-030332.step1.purchase.json`, `TD-TC-030332.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (step 1)`<br><br>**Step 2: What the test data sends / setup.** `1128` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C3 (30-11): opened TC-030332; chip-read entry mode 05 with expiry-only card data (precedent: D-13 expiry-only on chip/stripe tests NEEDS_SME). ⚠️<br><br>**Step 4: Action.** Track 2 data after '=' or a keyed entry mode

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-030320`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TC-030320; card type 001 'BUYPASS fleet' with a Fleet segment on a PINless debit test is doubtful, but the compendium has no rule fixing the PINless POS Debit card type, so the validator's 020 cannot be confirmed.<br><br>**Action:** 020 (validator)<br><br>**Recorded review:** `ca54b275`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030320** (BR45_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030320.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code (Element 78)`<br><br>**Step 2: What the test data sends / setup.** `0001` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TC-030320; card type 001 'BUYPASS fleet' with a Fleet segment on a PINless debit test is doubtful, but the compendium has no rule fixing the PINless POS Debit card type, so the validator's 020 cannot be confirmed. ⚠️<br><br>**Step 4: Action.** 020 (validator)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-030333`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): opened TC-030333; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value).<br><br>**Action:** a second terminal set up at BUYPASS<br><br>**Recorded review:** `493cbed2`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030333** (BR45_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Time-out Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-030333.step1.purchase.json`, `TD-TC-030333.step2.timeout-reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Terminal Identifier (step 2)`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): opened TC-030333; step 2 deliberately uses a different generated Terminal Identifier (the test's objective); whether BUYPASS must register it is an environment/setup question (part D: C-07 environment value). ⚠️<br><br>**Step 4: Action.** a second terminal set up at BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-030415`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened TC-030415; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME).<br><br>**Action:** one Response Code<br><br>**Recorded review:** `295b945f`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030415** (BR45_TS3_TC29)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → approved"*<br>**Goal:** Happy path: Purchase Reversal as described on p.86 (support to confirm)<br>**File:** `TD-TC-030415.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened TC-030415; several acceptable response codes without a stated host setup (precedent: C-04 NEEDS_SME). ⚠️<br><br>**Step 4: Action.** one Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-030504`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TC-030504; Table 005 = 101, entry mode 10 (stored credential), with a 4-digit expiry; no rule states MMYY or YYMM for stored credentials (precedent: S-xx NEEDS_SME).<br><br>**Action:** expiry format for stored credentials - to confirm<br><br>**Recorded review:** `b12d9c46`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030504** (BR45_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-030504.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0532` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TC-030504; Table 005 = 101, entry mode 10 (stored credential), with a 4-digit expiry; no rule states MMYY or YYMM for stored credentials (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials - to confirm

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-030561`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals after a Merchandise Return: the net amount is negative, but ATL105 defines no sign for the totals amounts.**<br><br>Worklist main C9 (30-11): opened TC-030561; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME).<br><br>**Action:** negative net amount - representation not stated<br><br>**Recorded review:** `84f2db86`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030561** (BR45_TS9_TC3)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Merchandise Return approved → Totals Request<br>**File:** `TD-TC-030561.step1.return.json`, `TD-TC-030561.step2.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 105 → Card Type Total Amount, Grand Total`<br><br>**Step 2: What the test data sends / setup.** `count 00001, amount 00000000, grand total 00000000` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened TC-030561; after a Merchandise Return the net amount is negative and ATL105 defines no sign for totals amounts (precedent: S-xx NEEDS_SME). ⚠️<br><br>**Step 4: Action.** negative net amount - representation not stated

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-030416`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TC-030416; the validator cites the credit list (Section 10.1.2), but Section 10.3.2 (ATL105 2026-3 PDF p.104) lists only Purchase, Merchandise Return\Refund and Time-out Reversal for PINless POS Debit, so the negative premise has a basis.<br><br>**Conclusion:** premise stated in ATL105<br><br>**Recorded review:** `efe22ad6`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/wells_fargo_paypoint_pinless_debit/Wells_Fargo_PayPoint_PINless_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-030416** (BR45_TS3_TC30)<br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit card (transaction not supported) → declined<br>**File:** `TD-TC-030416.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective`<br><br>**Step 2: What the test data sends / setup.** `Mail/Phone Reversal (Transaction Type C) on PINless debit → declined` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TC-030416; the validator cites the credit list (Section 10.1.2), but Section 10.3.2 (ATL105 2026-3 PDF p.104) lists only Purchase, Merchandise Return\Refund and Time-out Reversal for PINless POS Debit, so the negative premise has a basis.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** premise stated in ATL105

</td>
</tr>
</tbody>
</table>
