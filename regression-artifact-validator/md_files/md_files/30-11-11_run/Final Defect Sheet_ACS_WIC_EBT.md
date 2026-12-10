# Run Set 30-11-2026: Defect Sheet (ACS WIC EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/acs_wic_ebt/test_cases/test_cases.jsonl>) (372 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/acs_wic_ebt/test_data>) (593 files)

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

**Main:** `atl105-full-generated-bcac3788ac`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `acs_wic_ebt:main:20261130-221746-646cd4` (status `finalized`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Result (validator)

</td>
<td align="left" valign="top">

**Main:** BLOCKED 2 · FAIL 369 · REVIEW 1

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

**Main:** [ACS_WIC_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md>) · easy-read: [ACS_WIC_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md>)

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

8-11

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

12-26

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

Recorded NEEDS_SME / NOT_IN_COMPENDIUM reviews (14 results) and unreviewed validator points to confirm

</td>
<td align="left" valign="top">

12-26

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

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 5 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `acs_wic_ebt@20261130-221746-646cd4`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**32 TCs** (Main)<br>TC-047568 → TD-TC-047568.step1.purchase.json, TD-TC-047568.step2.reversal.json<br>TC-047569 → TD-TC-047569.step1.purchase.json, TD-TC-047569.step2.reversal.json<br>TC-047573 → TD-TC-047573.step1.purchase.json, TD-TC-047573.step2.reversal.json<br>TC-047574 → TD-TC-047574.step1.purchase.json, TD-TC-047574.step2.reversal.json, TD-TC-047574.step3.totals.json<br>TC-047592 → TD-TC-047592.step1.purchase.json, TD-TC-047592.step2.reversal.json<br>TC-047593 → TD-TC-047593.step1.purchase.json, TD-TC-047593.step2.reversal.json<br>TC-047597 → TD-TC-047597.step1.purchase.json, TD-TC-047597.step2.reversal.json<br>TC-047598 → TD-TC-047598.step1.purchase.json, TD-TC-047598.step2.reversal.json, TD-TC-047598.step3.totals.json<br>TC-047616 → TD-TC-047616.step1.purchase.json, TD-TC-047616.step2.reversal.json<br>TC-047617 → TD-TC-047617.step1.purchase.json, TD-TC-047617.step2.reversal.json<br>TC-047620 → TD-TC-047620.step1.purchase.json, TD-TC-047620.step2.reversal.json<br>TC-047621 → TD-TC-047621.step1.purchase.json, TD-TC-047621.step2.reversal.json, TD-TC-047621.step3.totals.json<br>TC-047726 → TD-TC-047726.step1.auth-only.json, TD-TC-047726.step2.cancellation.json<br>TC-047727 → TD-TC-047727.step1.auth-only.json, TD-TC-047727.step2.cancellation.json<br>TC-047730 → TD-TC-047730.step1.auth-only.json, TD-TC-047730.step2.cancellation.json<br>TC-047732 → TD-TC-047732.step1.auth-only.json, TD-TC-047732.step2.completion.json, TD-TC-047732.step3.reversal.json<br>TC-047735 → TD-TC-047735.step1.auth-only.json, TD-TC-047735.step2.cancellation.json, TD-TC-047735.step3.cancellation.json<br>TC-047736 → TD-TC-047736.step1.auth-only.json, TD-TC-047736.step2.cancellation.json, TD-TC-047736.step3.totals.json<br>TC-047742 → TD-TC-047742.step1.auth-only.json, TD-TC-047742.step2.cancellation.json<br>TC-047743 → TD-TC-047743.step1.auth-only.json, TD-TC-047743.step2.cancellation.json<br>TC-047746 → TD-TC-047746.step1.auth-only.json, TD-TC-047746.step2.cancellation.json<br>TC-047748 → TD-TC-047748.step1.auth-only.json, TD-TC-047748.step2.completion.json, TD-TC-047748.step3.reversal.json<br>TC-047751 → TD-TC-047751.step1.auth-only.json, TD-TC-047751.step2.cancellation.json, TD-TC-047751.step3.cancellation.json<br>TC-047752 → TD-TC-047752.step1.auth-only.json, TD-TC-047752.step2.cancellation.json, TD-TC-047752.step3.totals.json<br>TC-047758 → TD-TC-047758.step1.auth-only.json, TD-TC-047758.step2.cancellation.json<br>TC-047759 → TD-TC-047759.step1.auth-only.json, TD-TC-047759.step2.cancellation.json<br>TC-047762 → TD-TC-047762.step1.auth-only.json, TD-TC-047762.step2.cancellation.json<br>TC-047764 → TD-TC-047764.step1.auth-only.json, TD-TC-047764.step2.completion.json, TD-TC-047764.step3.reversal.json<br>TC-047767 → TD-TC-047767.step1.auth-only.json, TD-TC-047767.step2.cancellation.json, TD-TC-047767.step3.cancellation.json<br>TC-047768 → TD-TC-047768.step1.auth-only.json, TD-TC-047768.step2.cancellation.json, TD-TC-047768.step3.totals.json<br>TC-047840 → TD-TC-047840.step1.purchase.json, TD-TC-047840.step2.reversal.json, TD-TC-047840.step3.reversal.json<br>TC-047842 → TD-TC-047842.step1.purchase.json, TD-TC-047842.step2.reversal.json, TD-TC-047842.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-047568.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1230' (December 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3012'; the file repeats '1230', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (high confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** format-valid YYMM stand-in (3012)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047568** (BR87_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047568.step1.purchase.json`, `TD-TC-047568.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047568.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532612923671711`**<br>• **Card Discretionary Block Data** = **`1230`**<br>• **Encrypted PIN Block Data** = **`46CF6C17BAD4524A299A0D940CC8880AE817`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`475681`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-047568.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532612923671711`**<br>• **Card Discretionary Block Data** = **`1230`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`8JZUPV`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-047568.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1230' (December 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3012'; the file repeats '1230', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `1230` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3012` - the expiry as YYMM (the original's MMYY `1230` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** format-valid YYMM stand-in (3012)<br><br>**Check by hand:** step 2, [TD-TC-047568.step2.reversal.json line 15](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047568.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-047667 → TD-TC-047667.step1.auth-only.json, TD-TC-047667.step2.completion.json, TD-TC-047667.step3.totals.json<br>TC-047668 → TD-TC-047668.step1.auth-only.json, TD-TC-047668.step2.totals.json<br>TC-047686 → TD-TC-047686.step1.auth-only.json, TD-TC-047686.step2.completion.json, TD-TC-047686.step3.totals.json<br>TC-047687 → TD-TC-047687.step1.auth-only.json, TD-TC-047687.step2.totals.json<br>TC-047705 → TD-TC-047705.step1.auth-only.json, TD-TC-047705.step2.completion.json, TD-TC-047705.step3.totals.json<br>TC-047706 → TD-TC-047706.step1.auth-only.json, TD-TC-047706.step2.totals.json<br>TC-047721 → TD-TC-047721.step1.auth-only.json, TD-TC-047721.step2.completion.json, TD-TC-047721.step3.totals.json<br>TC-047722 → TD-TC-047722.step1.auth-only.json, TD-TC-047722.step2.totals.json<br>TC-047737 → TD-TC-047737.step1.auth-only.json, TD-TC-047737.step2.completion.json, TD-TC-047737.step3.totals.json<br>TC-047738 → TD-TC-047738.step1.auth-only.json, TD-TC-047738.step2.totals.json<br>TC-047753 → TD-TC-047753.step1.auth-only.json, TD-TC-047753.step2.completion.json, TD-TC-047753.step3.totals.json<br>TC-047754 → TD-TC-047754.step1.auth-only.json, TD-TC-047754.step2.totals.json<br>TC-047769 → TD-TC-047769.step1.auth-only.json, TD-TC-047769.step2.completion.json, TD-TC-047769.step3.totals.json<br>TC-047770 → TD-TC-047770.step1.auth-only.json, TD-TC-047770.step2.totals.json<br>TC-047785 → TD-TC-047785.step1.auth-only.json, TD-TC-047785.step2.completion.json, TD-TC-047785.step3.totals.json<br>TC-047786 → TD-TC-047786.step1.auth-only.json, TD-TC-047786.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047667** (BR87_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-047667.step1.auth-only.json`, `TD-TC-047667.step2.completion.json`, `TD-TC-047667.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047667.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `073`<br>• **Account Number** = **`5560948993859389`**<br>• **Card Discretionary Block Data** = **`30052012987258898110`**<br>• **Encrypted PIN Block Data** = **`018001E05DC711D6F76719B8B18CB58114BE`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`476671`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047667.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560948993859389`**<br>• **Card Discretionary Block Data** = **`3005`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`476671`**<br>• **Approval Number** = **`R2QGDI`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-047667.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`26KYTPGE`**<br>• **Software Version** = **`FEFVTT9X`**<br>• **Firmware Version** = **`B5O8YDMF`**<br>• **Sequence Number** = **`476672`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** amount 00001500 for the completed purchase of 1500 (count 1)<br><br>**Check by hand:** step 3, [TD-TC-047667.step3.totals.json line 5](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047667.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**81 TCs** (Main)<br>TC-047459 → TD-TC-047459.step1.purchase.json, TD-TC-047459.step2.reversal.json<br>TC-047486 → TD-TC-047486.step1.purchase.json, TD-TC-047486.step2.reversal.json<br>TC-047487 → TD-TC-047487.step1.purchase.json, TD-TC-047487.step2.reversal.json<br>TC-047513 → TD-TC-047513.step1.purchase.json, TD-TC-047513.step2.reversal.json<br>TC-047514 → TD-TC-047514.step1.purchase.json, TD-TC-047514.step2.reversal.json<br>TC-047529 → TD-TC-047529.json<br>TC-047530 → TD-TC-047530.json<br>TC-047544 → TD-TC-047544.step1.purchase.json, TD-TC-047544.step2.reversal.json<br>TC-047545 → TD-TC-047545.step1.purchase.json, TD-TC-047545.step2.reversal.json<br>TC-047568 → TD-TC-047568.step1.purchase.json, TD-TC-047568.step2.reversal.json<br>TC-047569 → TD-TC-047569.step1.purchase.json, TD-TC-047569.step2.reversal.json<br>TC-047592 → TD-TC-047592.step1.purchase.json, TD-TC-047592.step2.reversal.json<br>TC-047593 → TD-TC-047593.step1.purchase.json, TD-TC-047593.step2.reversal.json<br>TC-047616 → TD-TC-047616.step1.purchase.json, TD-TC-047616.step2.reversal.json<br>TC-047617 → TD-TC-047617.step1.purchase.json, TD-TC-047617.step2.reversal.json<br>TC-047640 → TD-TC-047640.step1.purchase.json, TD-TC-047640.step2.reversal.json<br>TC-047641 → TD-TC-047641.step1.purchase.json, TD-TC-047641.step2.reversal.json<br>TC-047654 → TD-TC-047654.step1.auth-only.json, TD-TC-047654.step2.cancellation.json<br>TC-047655 → TD-TC-047655.step1.auth-only.json, TD-TC-047655.step2.cancellation.json<br>TC-047656 → TD-TC-047656.step1.auth-only.json, TD-TC-047656.step2.completion.json<br>TC-047657 → TD-TC-047657.step1.auth-only.json, TD-TC-047657.step2.completion.json<br>TC-047665 → TD-TC-047665.step1.auth-only.json, TD-TC-047665.step2.cancellation.json, TD-TC-047665.step3.cancellation.json<br>TC-047670 → TD-TC-047670.step1.auth-only.json, TD-TC-047670.step2.completion.json<br>TC-047673 → TD-TC-047673.step1.auth-only.json, TD-TC-047673.step2.cancellation.json<br>TC-047674 → TD-TC-047674.step1.auth-only.json, TD-TC-047674.step2.cancellation.json<br>TC-047675 → TD-TC-047675.step1.auth-only.json, TD-TC-047675.step2.completion.json<br>TC-047676 → TD-TC-047676.step1.auth-only.json, TD-TC-047676.step2.completion.json<br>TC-047684 → TD-TC-047684.step1.auth-only.json, TD-TC-047684.step2.cancellation.json, TD-TC-047684.step3.cancellation.json<br>TC-047689 → TD-TC-047689.step1.auth-only.json, TD-TC-047689.step2.completion.json<br>TC-047694 → TD-TC-047694.step1.auth-only.json, TD-TC-047694.step2.cancellation.json<br>TC-047695 → TD-TC-047695.step1.auth-only.json, TD-TC-047695.step2.cancellation.json<br>TC-047696 → TD-TC-047696.step1.auth-only.json, TD-TC-047696.step2.completion.json<br>TC-047697 → TD-TC-047697.step1.auth-only.json, TD-TC-047697.step2.completion.json<br>TC-047703 → TD-TC-047703.step1.auth-only.json, TD-TC-047703.step2.cancellation.json, TD-TC-047703.step3.cancellation.json<br>TC-047707 → TD-TC-047707.step1.auth-only.json, TD-TC-047707.step2.completion.json<br>TC-047710 → TD-TC-047710.step1.auth-only.json, TD-TC-047710.step2.cancellation.json<br>TC-047711 → TD-TC-047711.step1.auth-only.json, TD-TC-047711.step2.cancellation.json<br>TC-047712 → TD-TC-047712.step1.auth-only.json, TD-TC-047712.step2.completion.json<br>TC-047713 → TD-TC-047713.step1.auth-only.json, TD-TC-047713.step2.completion.json<br>TC-047719 → TD-TC-047719.step1.auth-only.json, TD-TC-047719.step2.cancellation.json, TD-TC-047719.step3.cancellation.json<br>TC-047723 → TD-TC-047723.step1.auth-only.json, TD-TC-047723.step2.completion.json<br>TC-047726 → TD-TC-047726.step1.auth-only.json, TD-TC-047726.step2.cancellation.json<br>TC-047727 → TD-TC-047727.step1.auth-only.json, TD-TC-047727.step2.cancellation.json<br>TC-047728 → TD-TC-047728.step1.auth-only.json, TD-TC-047728.step2.completion.json<br>TC-047729 → TD-TC-047729.step1.auth-only.json, TD-TC-047729.step2.completion.json<br>TC-047735 → TD-TC-047735.step1.auth-only.json, TD-TC-047735.step2.cancellation.json, TD-TC-047735.step3.cancellation.json<br>TC-047739 → TD-TC-047739.step1.auth-only.json, TD-TC-047739.step2.completion.json<br>TC-047742 → TD-TC-047742.step1.auth-only.json, TD-TC-047742.step2.cancellation.json<br>TC-047743 → TD-TC-047743.step1.auth-only.json, TD-TC-047743.step2.cancellation.json<br>TC-047744 → TD-TC-047744.step1.auth-only.json, TD-TC-047744.step2.completion.json<br>TC-047745 → TD-TC-047745.step1.auth-only.json, TD-TC-047745.step2.completion.json<br>TC-047751 → TD-TC-047751.step1.auth-only.json, TD-TC-047751.step2.cancellation.json, TD-TC-047751.step3.cancellation.json<br>TC-047755 → TD-TC-047755.step1.auth-only.json, TD-TC-047755.step2.completion.json<br>TC-047758 → TD-TC-047758.step1.auth-only.json, TD-TC-047758.step2.cancellation.json<br>TC-047759 → TD-TC-047759.step1.auth-only.json, TD-TC-047759.step2.cancellation.json<br>TC-047760 → TD-TC-047760.step1.auth-only.json, TD-TC-047760.step2.completion.json<br>TC-047761 → TD-TC-047761.step1.auth-only.json, TD-TC-047761.step2.completion.json<br>TC-047767 → TD-TC-047767.step1.auth-only.json, TD-TC-047767.step2.cancellation.json, TD-TC-047767.step3.cancellation.json<br>TC-047771 → TD-TC-047771.step1.auth-only.json, TD-TC-047771.step2.completion.json<br>TC-047774 → TD-TC-047774.step1.auth-only.json, TD-TC-047774.step2.cancellation.json<br>TC-047775 → TD-TC-047775.step1.auth-only.json, TD-TC-047775.step2.cancellation.json<br>TC-047776 → TD-TC-047776.step1.auth-only.json, TD-TC-047776.step2.completion.json<br>TC-047777 → TD-TC-047777.step1.auth-only.json, TD-TC-047777.step2.completion.json<br>TC-047783 → TD-TC-047783.step1.auth-only.json, TD-TC-047783.step2.cancellation.json, TD-TC-047783.step3.cancellation.json<br>TC-047787 → TD-TC-047787.step1.auth-only.json, TD-TC-047787.step2.completion.json<br>TC-047830 → TD-TC-047830.step1.purchase.json, TD-TC-047830.step2.reversal.json, TD-TC-047830.step3.reversal.json<br>TC-047833 → TD-TC-047833.step1.purchase.json, TD-TC-047833.step2.reversal.json, TD-TC-047833.step3.reversal.json<br>TC-047836 → TD-TC-047836.step1.purchase.json, TD-TC-047836.step2.reversal.json, TD-TC-047836.step3.reversal.json<br>TC-047838 → TD-TC-047838.step1.purchase.json, TD-TC-047838.step2.reversal.json, TD-TC-047838.step3.reversal.json<br>TC-047840 → TD-TC-047840.step1.purchase.json, TD-TC-047840.step2.reversal.json, TD-TC-047840.step3.reversal.json<br>TC-047842 → TD-TC-047842.step1.purchase.json, TD-TC-047842.step2.reversal.json, TD-TC-047842.step3.reversal.json<br>TC-047844 → TD-TC-047844.step1.purchase.json, TD-TC-047844.step2.reversal.json, TD-TC-047844.step3.reversal.json<br>TC-047866 → TD-TC-047866.json<br>TC-047867 → TD-TC-047867.json<br>TC-047868 → TD-TC-047868.json<br>TC-047869 → TD-TC-047869.json<br>TC-047870 → TD-TC-047870.json<br>TC-047871 → TD-TC-047871.json<br>TC-047872 → TD-TC-047872.json<br>TC-047877 → TD-TC-047877.json<br>TC-047879 → TD-TC-047879.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047458.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047459** (BR87_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047459.step1.purchase.json`, `TD-TC-047459.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047459.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5560888694983627`**<br>• **Card Discretionary Block Data** = **`28072012631897957510`**<br>• **Encrypted PIN Block Data** = **`B9181355A15946370D79E1AC5395600A097E`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474591`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047459.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560888694983627`**<br>• **Card Discretionary Block Data** = **`2807`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474591`**<br>• **Approval Number** = **`1FCQ7D`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-047459.step1.purchase.json line 10](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047459.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-047616 → TD-TC-047616.step1.purchase.json, TD-TC-047616.step2.reversal.json<br>TC-047617 → TD-TC-047617.step1.purchase.json, TD-TC-047617.step2.reversal.json<br>TC-047758 → TD-TC-047758.step1.auth-only.json, TD-TC-047758.step2.cancellation.json<br>TC-047759 → TD-TC-047759.step1.auth-only.json, TD-TC-047759.step2.cancellation.json<br>TC-047760 → TD-TC-047760.step1.auth-only.json, TD-TC-047760.step2.completion.json<br>TC-047761 → TD-TC-047761.step1.auth-only.json, TD-TC-047761.step2.completion.json<br>TC-047767 → TD-TC-047767.step1.auth-only.json, TD-TC-047767.step2.cancellation.json, TD-TC-047767.step3.cancellation.json<br>TC-047771 → TD-TC-047771.step1.auth-only.json, TD-TC-047771.step2.completion.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047616** (BR87_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047616.step1.purchase.json`, `TD-TC-047616.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047616.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560950453651892`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Encrypted PIN Block Data** = **`25191B19508ABE63D33FE0457C086B7DEF10`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`476161`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-047616.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560950453651892`**<br>• **Card Discretionary Block Data** = **`0527`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`GQQOM2`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-047616.step1.purchase.json line 27](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047616.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**286 TCs** (Main)<br>TC-047447 → TD-TC-047447.json<br>TC-047448 → TD-TC-047448.json<br>TC-047449 → TD-TC-047449.json<br>TC-047450 → TD-TC-047450.json<br>TC-047451 → TD-TC-047451.json<br>TC-047452 → TD-TC-047452.json<br>TC-047453 → TD-TC-047453.json<br>TC-047454 → TD-TC-047454.json<br>TC-047455 → TD-TC-047455.json<br>TC-047456 → TD-TC-047456.json<br>TC-047457 → TD-TC-047457.json<br>TC-047460 → TD-TC-047460.json<br>TC-047461 → TD-TC-047461.json<br>TC-047462 → TD-TC-047462.json<br>TC-047463 → TD-TC-047463.step1.purchase.json, TD-TC-047463.step2.reversal.json<br>TC-047464 → TD-TC-047464.step1.purchase.json, TD-TC-047464.step2.reversal.json, TD-TC-047464.step3.totals.json<br>TC-047465 → TD-TC-047465.step1.purchase.json, TD-TC-047465.step2.totals.json<br>TC-047466 → TD-TC-047466.json<br>TC-047467 → TD-TC-047467.json<br>TC-047468 → TD-TC-047468.json<br>TC-047469 → TD-TC-047469.json<br>TC-047470 → TD-TC-047470.json<br>TC-047471 → TD-TC-047471.json<br>TC-047473 → TD-TC-047473.json<br>TC-047474 → TD-TC-047474.json<br>TC-047475 → TD-TC-047475.json<br>TC-047476 → TD-TC-047476.json<br>TC-047477 → TD-TC-047477.json<br>TC-047478 → TD-TC-047478.json<br>TC-047479 → TD-TC-047479.json<br>TC-047480 → TD-TC-047480.json<br>TC-047481 → TD-TC-047481.json<br>TC-047482 → TD-TC-047482.json<br>TC-047483 → TD-TC-047483.json<br>TC-047484 → TD-TC-047484.json<br>TC-047485 → TD-TC-047485.json<br>TC-047488 → TD-TC-047488.json<br>TC-047489 → TD-TC-047489.json<br>TC-047490 → TD-TC-047490.json<br>TC-047491 → TD-TC-047491.json<br>TC-047492 → TD-TC-047492.step1.purchase.json, TD-TC-047492.step2.reversal.json<br>TC-047493 → TD-TC-047493.step1.purchase.json, TD-TC-047493.step2.reversal.json, TD-TC-047493.step3.totals.json<br>TC-047494 → TD-TC-047494.step1.purchase.json, TD-TC-047494.step2.totals.json<br>TC-047495 → TD-TC-047495.json<br>TC-047496 → TD-TC-047496.json<br>TC-047497 → TD-TC-047497.json<br>TC-047498 → TD-TC-047498.json<br>TC-047500 → TD-TC-047500.json<br>TC-047501 → TD-TC-047501.step1.purchase.json, TD-TC-047501.step2.reversal.json<br>TC-047502 → TD-TC-047502.json<br>TC-047504 → TD-TC-047504.json<br>TC-047505 → TD-TC-047505.json<br>TC-047506 → TD-TC-047506.json<br>TC-047507 → TD-TC-047507.json<br>TC-047509 → TD-TC-047509.json<br>TC-047510 → TD-TC-047510.json<br>TC-047511 → TD-TC-047511.json<br>TC-047512 → TD-TC-047512.json<br>TC-047515 → TD-TC-047515.json<br>TC-047517 → TD-TC-047517.json<br>TC-047518 → TD-TC-047518.step1.purchase.json, TD-TC-047518.step2.reversal.json<br>TC-047519 → TD-TC-047519.step1.purchase.json, TD-TC-047519.step2.reversal.json, TD-TC-047519.step3.totals.json<br>TC-047520 → TD-TC-047520.step1.purchase.json, TD-TC-047520.step2.totals.json<br>TC-047522 → TD-TC-047522.json<br>TC-047523 → TD-TC-047523.json<br>TC-047526 → TD-TC-047526.json<br>TC-047527 → TD-TC-047527.json<br>TC-047528 → TD-TC-047528.json<br>TC-047531 → TD-TC-047531.json<br>TC-047532 → TD-TC-047532.json<br>TC-047533 → TD-TC-047533.json<br>TC-047535 → TD-TC-047535.json<br>TC-047536 → TD-TC-047536.json<br>TC-047537 → TD-TC-047537.json<br>TC-047538 → TD-TC-047538.json<br>TC-047540 → TD-TC-047540.json<br>TC-047541 → TD-TC-047541.json<br>TC-047542 → TD-TC-047542.json<br>TC-047543 → TD-TC-047543.json<br>TC-047546 → TD-TC-047546.json<br>TC-047548 → TD-TC-047548.json<br>TC-047549 → TD-TC-047549.step1.purchase.json, TD-TC-047549.step2.reversal.json<br>TC-047550 → TD-TC-047550.step1.purchase.json, TD-TC-047550.step2.reversal.json, TD-TC-047550.step3.totals.json<br>TC-047551 → TD-TC-047551.step1.purchase.json, TD-TC-047551.step2.totals.json<br>TC-047553 → TD-TC-047553.json<br>TC-047554 → TD-TC-047554.json<br>TC-047557 → TD-TC-047557.json<br>TC-047559 → TD-TC-047559.json<br>TC-047560 → TD-TC-047560.json<br>TC-047561 → TD-TC-047561.json<br>TC-047562 → TD-TC-047562.json<br>TC-047564 → TD-TC-047564.json<br>TC-047565 → TD-TC-047565.json<br>TC-047566 → TD-TC-047566.json<br>TC-047567 → TD-TC-047567.json<br>TC-047570 → TD-TC-047570.json<br>TC-047572 → TD-TC-047572.json<br>TC-047573 → TD-TC-047573.step1.purchase.json, TD-TC-047573.step2.reversal.json<br>TC-047574 → TD-TC-047574.step1.purchase.json, TD-TC-047574.step2.reversal.json, TD-TC-047574.step3.totals.json<br>TC-047575 → TD-TC-047575.step1.purchase.json, TD-TC-047575.step2.totals.json<br>TC-047577 → TD-TC-047577.json<br>TC-047578 → TD-TC-047578.json<br>TC-047581 → TD-TC-047581.json<br>TC-047583 → TD-TC-047583.json<br>TC-047584 → TD-TC-047584.json<br>TC-047585 → TD-TC-047585.json<br>TC-047586 → TD-TC-047586.json<br>TC-047588 → TD-TC-047588.json<br>TC-047589 → TD-TC-047589.json<br>TC-047590 → TD-TC-047590.json<br>TC-047591 → TD-TC-047591.json<br>TC-047594 → TD-TC-047594.json<br>TC-047596 → TD-TC-047596.json<br>TC-047597 → TD-TC-047597.step1.purchase.json, TD-TC-047597.step2.reversal.json<br>TC-047598 → TD-TC-047598.step1.purchase.json, TD-TC-047598.step2.reversal.json, TD-TC-047598.step3.totals.json<br>TC-047599 → TD-TC-047599.step1.purchase.json, TD-TC-047599.step2.totals.json<br>TC-047601 → TD-TC-047601.json<br>TC-047602 → TD-TC-047602.json<br>TC-047605 → TD-TC-047605.json<br>TC-047607 → TD-TC-047607.json<br>TC-047608 → TD-TC-047608.json<br>TC-047609 → TD-TC-047609.json<br>TC-047610 → TD-TC-047610.json<br>TC-047612 → TD-TC-047612.json<br>TC-047613 → TD-TC-047613.json<br>TC-047614 → TD-TC-047614.json<br>TC-047615 → TD-TC-047615.json<br>TC-047618 → TD-TC-047618.json<br>TC-047619 → TD-TC-047619.json<br>TC-047620 → TD-TC-047620.step1.purchase.json, TD-TC-047620.step2.reversal.json<br>TC-047621 → TD-TC-047621.step1.purchase.json, TD-TC-047621.step2.reversal.json, TD-TC-047621.step3.totals.json<br>TC-047622 → TD-TC-047622.step1.purchase.json, TD-TC-047622.step2.totals.json<br>TC-047623 → TD-TC-047623.json<br>TC-047624 → TD-TC-047624.json<br>TC-047628 → TD-TC-047628.json<br>TC-047629 → TD-TC-047629.json<br>TC-047631 → TD-TC-047631.json<br>TC-047632 → TD-TC-047632.json<br>TC-047633 → TD-TC-047633.json<br>TC-047634 → TD-TC-047634.json<br>TC-047636 → TD-TC-047636.json<br>TC-047637 → TD-TC-047637.json<br>TC-047638 → TD-TC-047638.json<br>TC-047639 → TD-TC-047639.json<br>TC-047642 → TD-TC-047642.json<br>TC-047644 → TD-TC-047644.json<br>TC-047645 → TD-TC-047645.step1.purchase.json, TD-TC-047645.step2.reversal.json<br>TC-047646 → TD-TC-047646.step1.purchase.json, TD-TC-047646.step2.reversal.json, TD-TC-047646.step3.totals.json<br>TC-047647 → TD-TC-047647.step1.purchase.json, TD-TC-047647.step2.totals.json<br>TC-047649 → TD-TC-047649.json<br>TC-047650 → TD-TC-047650.json<br>TC-047653 → TD-TC-047653.json<br>TC-047658 → TD-TC-047658.step1.auth-only.json, TD-TC-047658.step2.cancellation.json<br>TC-047659 → TD-TC-047659.step1.auth-only.json, TD-TC-047659.step2.completion.json<br>TC-047660 → TD-TC-047660.step1.auth-only.json, TD-TC-047660.step2.completion.json, TD-TC-047660.step3.reversal.json<br>TC-047661 → TD-TC-047661.step1.auth-only.json, TD-TC-047661.step2.completion.json<br>TC-047662 → TD-TC-047662.step1.auth-only.json, TD-TC-047662.step2.completion.json<br>TC-047663 → TD-TC-047663.step1.auth-only.json, TD-TC-047663.step2.completion.json<br>TC-047664 → TD-TC-047664.step1.auth-only.json, TD-TC-047664.step2.completion.json<br>TC-047666 → TD-TC-047666.step1.auth-only.json, TD-TC-047666.step2.cancellation.json, TD-TC-047666.step3.totals.json<br>TC-047667 → TD-TC-047667.step1.auth-only.json, TD-TC-047667.step2.completion.json, TD-TC-047667.step3.totals.json<br>TC-047668 → TD-TC-047668.step1.auth-only.json, TD-TC-047668.step2.totals.json<br>TC-047669 → TD-TC-047669.json<br>TC-047672 → TD-TC-047672.json<br>TC-047677 → TD-TC-047677.step1.auth-only.json, TD-TC-047677.step2.cancellation.json<br>TC-047678 → TD-TC-047678.step1.auth-only.json, TD-TC-047678.step2.completion.json<br>TC-047679 → TD-TC-047679.step1.auth-only.json, TD-TC-047679.step2.completion.json, TD-TC-047679.step3.reversal.json<br>TC-047680 → TD-TC-047680.step1.auth-only.json, TD-TC-047680.step2.completion.json<br>TC-047681 → TD-TC-047681.step1.auth-only.json, TD-TC-047681.step2.completion.json<br>TC-047682 → TD-TC-047682.step1.auth-only.json, TD-TC-047682.step2.completion.json<br>TC-047683 → TD-TC-047683.step1.auth-only.json, TD-TC-047683.step2.completion.json<br>TC-047685 → TD-TC-047685.step1.auth-only.json, TD-TC-047685.step2.cancellation.json, TD-TC-047685.step3.totals.json<br>TC-047686 → TD-TC-047686.step1.auth-only.json, TD-TC-047686.step2.completion.json, TD-TC-047686.step3.totals.json<br>TC-047687 → TD-TC-047687.step1.auth-only.json, TD-TC-047687.step2.totals.json<br>TC-047688 → TD-TC-047688.json<br>TC-047691 → TD-TC-047691.step1.auth-only.json, TD-TC-047691.step2.cancellation.json<br>TC-047692 → TD-TC-047692.step1.auth-only.json, TD-TC-047692.step2.completion.json<br>TC-047693 → TD-TC-047693.json<br>TC-047698 → TD-TC-047698.step1.auth-only.json, TD-TC-047698.step2.cancellation.json<br>TC-047699 → TD-TC-047699.step1.auth-only.json, TD-TC-047699.step2.completion.json<br>TC-047700 → TD-TC-047700.step1.auth-only.json, TD-TC-047700.step2.completion.json, TD-TC-047700.step3.reversal.json<br>TC-047701 → TD-TC-047701.step1.auth-only.json, TD-TC-047701.step2.completion.json<br>TC-047702 → TD-TC-047702.step1.auth-only.json, TD-TC-047702.step2.completion.json<br>TC-047704 → TD-TC-047704.step1.auth-only.json, TD-TC-047704.step2.cancellation.json, TD-TC-047704.step3.totals.json<br>TC-047705 → TD-TC-047705.step1.auth-only.json, TD-TC-047705.step2.completion.json, TD-TC-047705.step3.totals.json<br>TC-047706 → TD-TC-047706.step1.auth-only.json, TD-TC-047706.step2.totals.json<br>TC-047709 → TD-TC-047709.json<br>TC-047714 → TD-TC-047714.step1.auth-only.json, TD-TC-047714.step2.cancellation.json<br>TC-047715 → TD-TC-047715.step1.auth-only.json, TD-TC-047715.step2.completion.json<br>TC-047716 → TD-TC-047716.step1.auth-only.json, TD-TC-047716.step2.completion.json, TD-TC-047716.step3.reversal.json<br>TC-047717 → TD-TC-047717.step1.auth-only.json, TD-TC-047717.step2.completion.json<br>TC-047718 → TD-TC-047718.step1.auth-only.json, TD-TC-047718.step2.completion.json<br>TC-047720 → TD-TC-047720.step1.auth-only.json, TD-TC-047720.step2.cancellation.json, TD-TC-047720.step3.totals.json<br>TC-047721 → TD-TC-047721.step1.auth-only.json, TD-TC-047721.step2.completion.json, TD-TC-047721.step3.totals.json<br>TC-047722 → TD-TC-047722.step1.auth-only.json, TD-TC-047722.step2.totals.json<br>TC-047725 → TD-TC-047725.json<br>TC-047730 → TD-TC-047730.step1.auth-only.json, TD-TC-047730.step2.cancellation.json<br>TC-047731 → TD-TC-047731.step1.auth-only.json, TD-TC-047731.step2.completion.json<br>TC-047732 → TD-TC-047732.step1.auth-only.json, TD-TC-047732.step2.completion.json, TD-TC-047732.step3.reversal.json<br>TC-047733 → TD-TC-047733.step1.auth-only.json, TD-TC-047733.step2.completion.json<br>TC-047734 → TD-TC-047734.step1.auth-only.json, TD-TC-047734.step2.completion.json<br>TC-047736 → TD-TC-047736.step1.auth-only.json, TD-TC-047736.step2.cancellation.json, TD-TC-047736.step3.totals.json<br>TC-047737 → TD-TC-047737.step1.auth-only.json, TD-TC-047737.step2.completion.json, TD-TC-047737.step3.totals.json<br>TC-047738 → TD-TC-047738.step1.auth-only.json, TD-TC-047738.step2.totals.json<br>TC-047741 → TD-TC-047741.json<br>TC-047746 → TD-TC-047746.step1.auth-only.json, TD-TC-047746.step2.cancellation.json<br>TC-047747 → TD-TC-047747.step1.auth-only.json, TD-TC-047747.step2.completion.json<br>TC-047748 → TD-TC-047748.step1.auth-only.json, TD-TC-047748.step2.completion.json, TD-TC-047748.step3.reversal.json<br>TC-047749 → TD-TC-047749.step1.auth-only.json, TD-TC-047749.step2.completion.json<br>TC-047750 → TD-TC-047750.step1.auth-only.json, TD-TC-047750.step2.completion.json<br>TC-047752 → TD-TC-047752.step1.auth-only.json, TD-TC-047752.step2.cancellation.json, TD-TC-047752.step3.totals.json<br>TC-047753 → TD-TC-047753.step1.auth-only.json, TD-TC-047753.step2.completion.json, TD-TC-047753.step3.totals.json<br>TC-047754 → TD-TC-047754.step1.auth-only.json, TD-TC-047754.step2.totals.json<br>TC-047757 → TD-TC-047757.json<br>TC-047762 → TD-TC-047762.step1.auth-only.json, TD-TC-047762.step2.cancellation.json<br>TC-047763 → TD-TC-047763.step1.auth-only.json, TD-TC-047763.step2.completion.json<br>TC-047764 → TD-TC-047764.step1.auth-only.json, TD-TC-047764.step2.completion.json, TD-TC-047764.step3.reversal.json<br>TC-047765 → TD-TC-047765.step1.auth-only.json, TD-TC-047765.step2.completion.json<br>TC-047766 → TD-TC-047766.step1.auth-only.json, TD-TC-047766.step2.completion.json<br>TC-047768 → TD-TC-047768.step1.auth-only.json, TD-TC-047768.step2.cancellation.json, TD-TC-047768.step3.totals.json<br>TC-047769 → TD-TC-047769.step1.auth-only.json, TD-TC-047769.step2.completion.json, TD-TC-047769.step3.totals.json<br>TC-047770 → TD-TC-047770.step1.auth-only.json, TD-TC-047770.step2.totals.json<br>TC-047773 → TD-TC-047773.json<br>TC-047778 → TD-TC-047778.step1.auth-only.json, TD-TC-047778.step2.cancellation.json<br>TC-047779 → TD-TC-047779.step1.auth-only.json, TD-TC-047779.step2.completion.json<br>TC-047780 → TD-TC-047780.step1.auth-only.json, TD-TC-047780.step2.completion.json, TD-TC-047780.step3.reversal.json<br>TC-047781 → TD-TC-047781.step1.auth-only.json, TD-TC-047781.step2.completion.json<br>TC-047782 → TD-TC-047782.step1.auth-only.json, TD-TC-047782.step2.completion.json<br>TC-047784 → TD-TC-047784.step1.auth-only.json, TD-TC-047784.step2.cancellation.json, TD-TC-047784.step3.totals.json<br>TC-047785 → TD-TC-047785.step1.auth-only.json, TD-TC-047785.step2.completion.json, TD-TC-047785.step3.totals.json<br>TC-047786 → TD-TC-047786.step1.auth-only.json, TD-TC-047786.step2.totals.json<br>TC-047789 → TD-TC-047789.json<br>TC-047790 → TD-TC-047790.step1.balance-inquiry.json, TD-TC-047790.step2.totals.json<br>TC-047791 → TD-TC-047791.json<br>TC-047793 → TD-TC-047793.json<br>TC-047794 → TD-TC-047794.step1.balance-inquiry.json, TD-TC-047794.step2.totals.json<br>TC-047795 → TD-TC-047795.json<br>TC-047797 → TD-TC-047797.json<br>TC-047798 → TD-TC-047798.step1.balance-inquiry.json, TD-TC-047798.step2.totals.json<br>TC-047800 → TD-TC-047800.json<br>TC-047801 → TD-TC-047801.step1.balance-inquiry.json, TD-TC-047801.step2.totals.json<br>TC-047803 → TD-TC-047803.json<br>TC-047804 → TD-TC-047804.step1.balance-inquiry.json, TD-TC-047804.step2.totals.json<br>TC-047806 → TD-TC-047806.json<br>TC-047807 → TD-TC-047807.step1.balance-inquiry.json, TD-TC-047807.step2.totals.json<br>TC-047809 → TD-TC-047809.json<br>TC-047810 → TD-TC-047810.step1.balance-inquiry.json, TD-TC-047810.step2.totals.json<br>TC-047812 → TD-TC-047812.json<br>TC-047813 → TD-TC-047813.step1.balance-inquiry.json, TD-TC-047813.step2.totals.json<br>TC-047815 → TD-TC-047815.json<br>TC-047816 → TD-TC-047816.json<br>TC-047817 → TD-TC-047817.json<br>TC-047818 → TD-TC-047818.json<br>TC-047819 → TD-TC-047819.json<br>TC-047820 → TD-TC-047820.json<br>TC-047821 → TD-TC-047821.json<br>TC-047822 → TD-TC-047822.json<br>TC-047823 → TD-TC-047823.json<br>TC-047824 → TD-TC-047824.json<br>TC-047825 → TD-TC-047825.json<br>TC-047826 → TD-TC-047826.json<br>TC-047827 → TD-TC-047827.json<br>TC-047828 → TD-TC-047828.json<br>TC-047829 → TD-TC-047829.json<br>TC-047831 → TD-TC-047831.json<br>TC-047832 → TD-TC-047832.json<br>TC-047834 → TD-TC-047834.json<br>TC-047835 → TD-TC-047835.json<br>TC-047837 → TD-TC-047837.json<br>TC-047839 → TD-TC-047839.json<br>TC-047841 → TD-TC-047841.json<br>TC-047843 → TD-TC-047843.json<br>TC-047845 → TD-TC-047845.json<br>TC-047847 → TD-TC-047847.json<br>TC-047849 → TD-TC-047849.json<br>TC-047851 → TD-TC-047851.json<br>TC-047853 → TD-TC-047853.json<br>TC-047855 → TD-TC-047855.json<br>TC-047857 → TD-TC-047857.json<br>TC-047859 → TD-TC-047859.json<br>TC-047860 → TD-TC-047860.json<br>TC-047861 → TD-TC-047861.json<br>TC-047862 → TD-TC-047862.json<br>TC-047863 → TD-TC-047863.json<br>TC-047864 → TD-TC-047864.json<br>TC-047865 → TD-TC-047865.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047446.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047447** (BR87_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-047447.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5533790797786598`**<br>• **Card Discretionary Block Data** = **`28042010454877491510`**<br>• **Encrypted PIN Block Data** = **`775820AC9F2A77B1764CA0A0F77376EE9ACA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-047447.json line 10](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047447.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-047465 → TD-TC-047465.step1.purchase.json, TD-TC-047465.step2.totals.json<br>TC-047494 → TD-TC-047494.step1.purchase.json, TD-TC-047494.step2.totals.json<br>TC-047520 → TD-TC-047520.step1.purchase.json, TD-TC-047520.step2.totals.json<br>TC-047551 → TD-TC-047551.step1.purchase.json, TD-TC-047551.step2.totals.json<br>TC-047575 → TD-TC-047575.step1.purchase.json, TD-TC-047575.step2.totals.json<br>TC-047599 → TD-TC-047599.step1.purchase.json, TD-TC-047599.step2.totals.json<br>TC-047622 → TD-TC-047622.step1.purchase.json, TD-TC-047622.step2.totals.json<br>TC-047647 → TD-TC-047647.step1.purchase.json, TD-TC-047647.step2.totals.json<br>TC-047667 → TD-TC-047667.step1.auth-only.json, TD-TC-047667.step2.completion.json, TD-TC-047667.step3.totals.json<br>TC-047668 → TD-TC-047668.step1.auth-only.json, TD-TC-047668.step2.totals.json<br>TC-047686 → TD-TC-047686.step1.auth-only.json, TD-TC-047686.step2.completion.json, TD-TC-047686.step3.totals.json<br>TC-047687 → TD-TC-047687.step1.auth-only.json, TD-TC-047687.step2.totals.json<br>TC-047705 → TD-TC-047705.step1.auth-only.json, TD-TC-047705.step2.completion.json, TD-TC-047705.step3.totals.json<br>TC-047706 → TD-TC-047706.step1.auth-only.json, TD-TC-047706.step2.totals.json<br>TC-047721 → TD-TC-047721.step1.auth-only.json, TD-TC-047721.step2.completion.json, TD-TC-047721.step3.totals.json<br>TC-047722 → TD-TC-047722.step1.auth-only.json, TD-TC-047722.step2.totals.json<br>TC-047737 → TD-TC-047737.step1.auth-only.json, TD-TC-047737.step2.completion.json, TD-TC-047737.step3.totals.json<br>TC-047738 → TD-TC-047738.step1.auth-only.json, TD-TC-047738.step2.totals.json<br>TC-047753 → TD-TC-047753.step1.auth-only.json, TD-TC-047753.step2.completion.json, TD-TC-047753.step3.totals.json<br>TC-047754 → TD-TC-047754.step1.auth-only.json, TD-TC-047754.step2.totals.json<br>TC-047769 → TD-TC-047769.step1.auth-only.json, TD-TC-047769.step2.completion.json, TD-TC-047769.step3.totals.json<br>TC-047770 → TD-TC-047770.step1.auth-only.json, TD-TC-047770.step2.totals.json<br>TC-047785 → TD-TC-047785.step1.auth-only.json, TD-TC-047785.step2.completion.json, TD-TC-047785.step3.totals.json<br>TC-047786 → TD-TC-047786.step1.auth-only.json, TD-TC-047786.step2.totals.json<br>TC-047790 → TD-TC-047790.step1.balance-inquiry.json, TD-TC-047790.step2.totals.json<br>TC-047794 → TD-TC-047794.step1.balance-inquiry.json, TD-TC-047794.step2.totals.json<br>TC-047798 → TD-TC-047798.step1.balance-inquiry.json, TD-TC-047798.step2.totals.json<br>TC-047801 → TD-TC-047801.step1.balance-inquiry.json, TD-TC-047801.step2.totals.json<br>TC-047804 → TD-TC-047804.step1.balance-inquiry.json, TD-TC-047804.step2.totals.json<br>TC-047807 → TD-TC-047807.step1.balance-inquiry.json, TD-TC-047807.step2.totals.json<br>TC-047810 → TD-TC-047810.step1.balance-inquiry.json, TD-TC-047810.step2.totals.json<br>TC-047813 → TD-TC-047813.step1.balance-inquiry.json, TD-TC-047813.step2.totals.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Card Label (Totals) is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** 'EF  ' is not the CC bucket of a MasterCard Credit card.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.365** (printed 13-32), Element 13 Card Label (Chapter 13): "Fixed length of four alphanumeric characters; left-aligned and space-filled" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**ATL105 2026-3, PDF p.234** (printed 12-20), Section 12.6 Totals Data Segment: "Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=234>)<br>
**ATL105 2026-3, PDF p.365** (printed 13-32): definition of Element 13 Card Label (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=365>)<br>
**Compendium p.60**: Element 13 Card Label, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=60>)<br><br>
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047465** (BR87_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-047465.step1.purchase.json`, `TD-TC-047465.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047465.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562768784753122`**<br>• **Card Discretionary Block Data** = **`30052011527836222410`**<br>• **Encrypted PIN Block Data** = **`857F5F2C2C2C28D2401F5DEF3E4581C49128`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474651`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047465.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`391ZIYBN`**<br>• **Software Version** = **`EX17TB3O`**<br>• **Firmware Version** = **`MM9Y634M`**<br>• **Sequence Number** = **`474652`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-047465.step2.totals.json line 20](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047465.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-047605 → TD-TC-047605.json<br>TC-047607 → TD-TC-047607.json<br>TC-047608 → TD-TC-047608.json<br>TC-047609 → TD-TC-047609.json<br>TC-047610 → TD-TC-047610.json<br>TC-047612 → TD-TC-047612.json<br>TC-047613 → TD-TC-047613.json<br>TC-047614 → TD-TC-047614.json<br>TC-047615 → TD-TC-047615.json<br>TC-047618 → TD-TC-047618.json<br>TC-047619 → TD-TC-047619.json<br>TC-047620 → TD-TC-047620.step1.purchase.json, TD-TC-047620.step2.reversal.json<br>TC-047621 → TD-TC-047621.step1.purchase.json, TD-TC-047621.step2.reversal.json, TD-TC-047621.step3.totals.json<br>TC-047622 → TD-TC-047622.step1.purchase.json, TD-TC-047622.step2.totals.json<br>TC-047623 → TD-TC-047623.json<br>TC-047624 → TD-TC-047624.json<br>TC-047628 → TD-TC-047628.json<br>TC-047757 → TD-TC-047757.json<br>TC-047762 → TD-TC-047762.step1.auth-only.json, TD-TC-047762.step2.cancellation.json<br>TC-047763 → TD-TC-047763.step1.auth-only.json, TD-TC-047763.step2.completion.json<br>TC-047764 → TD-TC-047764.step1.auth-only.json, TD-TC-047764.step2.completion.json, TD-TC-047764.step3.reversal.json<br>TC-047765 → TD-TC-047765.step1.auth-only.json, TD-TC-047765.step2.completion.json<br>TC-047766 → TD-TC-047766.step1.auth-only.json, TD-TC-047766.step2.completion.json<br>TC-047768 → TD-TC-047768.step1.auth-only.json, TD-TC-047768.step2.cancellation.json, TD-TC-047768.step3.totals.json<br>TC-047769 → TD-TC-047769.step1.auth-only.json, TD-TC-047769.step2.completion.json, TD-TC-047769.step3.totals.json<br>TC-047770 → TD-TC-047770.step1.auth-only.json, TD-TC-047770.step2.totals.json<br>TC-047809 → TD-TC-047809.json<br>TC-047810 → TD-TC-047810.step1.balance-inquiry.json, TD-TC-047810.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567402126110198`**<br>• **Card Discretionary Block Data** = **`0728`**<br>• **Encrypted PIN Block Data** = **`422C73838D346D19C3E92C5951C2D9438263`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`476051`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-047605.json line 27](<../../../../30_11_11_full_run/acs_wic_ebt/test_data/TD-TC-047605.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-047868 → TD-TC-047868.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047530.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047868** (BR87_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-047868.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533786903968716`**<br>• **Card Discretionary Block Data** = **`28052019729676481710`**<br>• **Encrypted PIN Block Data** = **`4C66888AAB04464A2CA3B23CF26F8298EA37`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478681`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 363](<../../../../30_11_11_full_run/acs_wic_ebt/test_cases/test_cases.jsonl#L363>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**77 TCs** (Main)<br>TC-047464 → TD-TC-047464.step1.purchase.json, TD-TC-047464.step2.reversal.json, TD-TC-047464.step3.totals.json<br>TC-047492 → TD-TC-047492.step1.purchase.json, TD-TC-047492.step2.reversal.json<br>TC-047493 → TD-TC-047493.step1.purchase.json, TD-TC-047493.step2.reversal.json, TD-TC-047493.step3.totals.json<br>TC-047501 → TD-TC-047501.step1.purchase.json, TD-TC-047501.step2.reversal.json<br>TC-047518 → TD-TC-047518.step1.purchase.json, TD-TC-047518.step2.reversal.json<br>TC-047519 → TD-TC-047519.step1.purchase.json, TD-TC-047519.step2.reversal.json, TD-TC-047519.step3.totals.json<br>TC-047528 → TD-TC-047528.json<br>TC-047531 → TD-TC-047531.json<br>TC-047532 → TD-TC-047532.json<br>TC-047549 → TD-TC-047549.step1.purchase.json, TD-TC-047549.step2.reversal.json<br>TC-047550 → TD-TC-047550.step1.purchase.json, TD-TC-047550.step2.reversal.json, TD-TC-047550.step3.totals.json<br>TC-047573 → TD-TC-047573.step1.purchase.json, TD-TC-047573.step2.reversal.json<br>TC-047574 → TD-TC-047574.step1.purchase.json, TD-TC-047574.step2.reversal.json, TD-TC-047574.step3.totals.json<br>TC-047597 → TD-TC-047597.step1.purchase.json, TD-TC-047597.step2.reversal.json<br>TC-047598 → TD-TC-047598.step1.purchase.json, TD-TC-047598.step2.reversal.json, TD-TC-047598.step3.totals.json<br>TC-047620 → TD-TC-047620.step1.purchase.json, TD-TC-047620.step2.reversal.json<br>TC-047621 → TD-TC-047621.step1.purchase.json, TD-TC-047621.step2.reversal.json, TD-TC-047621.step3.totals.json<br>TC-047645 → TD-TC-047645.step1.purchase.json, TD-TC-047645.step2.reversal.json<br>TC-047646 → TD-TC-047646.step1.purchase.json, TD-TC-047646.step2.reversal.json, TD-TC-047646.step3.totals.json<br>TC-047658 → TD-TC-047658.step1.auth-only.json, TD-TC-047658.step2.cancellation.json<br>TC-047660 → TD-TC-047660.step1.auth-only.json, TD-TC-047660.step2.completion.json, TD-TC-047660.step3.reversal.json<br>TC-047665 → TD-TC-047665.step1.auth-only.json, TD-TC-047665.step2.cancellation.json, TD-TC-047665.step3.cancellation.json<br>TC-047666 → TD-TC-047666.step1.auth-only.json, TD-TC-047666.step2.cancellation.json, TD-TC-047666.step3.totals.json<br>TC-047677 → TD-TC-047677.step1.auth-only.json, TD-TC-047677.step2.cancellation.json<br>TC-047679 → TD-TC-047679.step1.auth-only.json, TD-TC-047679.step2.completion.json, TD-TC-047679.step3.reversal.json<br>TC-047684 → TD-TC-047684.step1.auth-only.json, TD-TC-047684.step2.cancellation.json, TD-TC-047684.step3.cancellation.json<br>TC-047685 → TD-TC-047685.step1.auth-only.json, TD-TC-047685.step2.cancellation.json, TD-TC-047685.step3.totals.json<br>TC-047691 → TD-TC-047691.step1.auth-only.json, TD-TC-047691.step2.cancellation.json<br>TC-047698 → TD-TC-047698.step1.auth-only.json, TD-TC-047698.step2.cancellation.json<br>TC-047700 → TD-TC-047700.step1.auth-only.json, TD-TC-047700.step2.completion.json, TD-TC-047700.step3.reversal.json<br>TC-047703 → TD-TC-047703.step1.auth-only.json, TD-TC-047703.step2.cancellation.json, TD-TC-047703.step3.cancellation.json<br>TC-047704 → TD-TC-047704.step1.auth-only.json, TD-TC-047704.step2.cancellation.json, TD-TC-047704.step3.totals.json<br>TC-047714 → TD-TC-047714.step1.auth-only.json, TD-TC-047714.step2.cancellation.json<br>TC-047716 → TD-TC-047716.step1.auth-only.json, TD-TC-047716.step2.completion.json, TD-TC-047716.step3.reversal.json<br>TC-047719 → TD-TC-047719.step1.auth-only.json, TD-TC-047719.step2.cancellation.json, TD-TC-047719.step3.cancellation.json<br>TC-047720 → TD-TC-047720.step1.auth-only.json, TD-TC-047720.step2.cancellation.json, TD-TC-047720.step3.totals.json<br>TC-047730 → TD-TC-047730.step1.auth-only.json, TD-TC-047730.step2.cancellation.json<br>TC-047732 → TD-TC-047732.step1.auth-only.json, TD-TC-047732.step2.completion.json, TD-TC-047732.step3.reversal.json<br>TC-047735 → TD-TC-047735.step1.auth-only.json, TD-TC-047735.step2.cancellation.json, TD-TC-047735.step3.cancellation.json<br>TC-047736 → TD-TC-047736.step1.auth-only.json, TD-TC-047736.step2.cancellation.json, TD-TC-047736.step3.totals.json<br>TC-047746 → TD-TC-047746.step1.auth-only.json, TD-TC-047746.step2.cancellation.json<br>TC-047748 → TD-TC-047748.step1.auth-only.json, TD-TC-047748.step2.completion.json, TD-TC-047748.step3.reversal.json<br>TC-047751 → TD-TC-047751.step1.auth-only.json, TD-TC-047751.step2.cancellation.json, TD-TC-047751.step3.cancellation.json<br>TC-047752 → TD-TC-047752.step1.auth-only.json, TD-TC-047752.step2.cancellation.json, TD-TC-047752.step3.totals.json<br>TC-047762 → TD-TC-047762.step1.auth-only.json, TD-TC-047762.step2.cancellation.json<br>TC-047764 → TD-TC-047764.step1.auth-only.json, TD-TC-047764.step2.completion.json, TD-TC-047764.step3.reversal.json<br>TC-047767 → TD-TC-047767.step1.auth-only.json, TD-TC-047767.step2.cancellation.json, TD-TC-047767.step3.cancellation.json<br>TC-047768 → TD-TC-047768.step1.auth-only.json, TD-TC-047768.step2.cancellation.json, TD-TC-047768.step3.totals.json<br>TC-047778 → TD-TC-047778.step1.auth-only.json, TD-TC-047778.step2.cancellation.json<br>TC-047780 → TD-TC-047780.step1.auth-only.json, TD-TC-047780.step2.completion.json, TD-TC-047780.step3.reversal.json<br>TC-047783 → TD-TC-047783.step1.auth-only.json, TD-TC-047783.step2.cancellation.json, TD-TC-047783.step3.cancellation.json<br>TC-047784 → TD-TC-047784.step1.auth-only.json, TD-TC-047784.step2.cancellation.json, TD-TC-047784.step3.totals.json<br>TC-047789 → TD-TC-047789.json<br>TC-047790 → TD-TC-047790.step1.balance-inquiry.json, TD-TC-047790.step2.totals.json<br>TC-047791 → TD-TC-047791.json<br>TC-047793 → TD-TC-047793.json<br>TC-047794 → TD-TC-047794.step1.balance-inquiry.json, TD-TC-047794.step2.totals.json<br>TC-047795 → TD-TC-047795.json<br>TC-047797 → TD-TC-047797.json<br>TC-047798 → TD-TC-047798.step1.balance-inquiry.json, TD-TC-047798.step2.totals.json<br>TC-047800 → TD-TC-047800.json<br>TC-047801 → TD-TC-047801.step1.balance-inquiry.json, TD-TC-047801.step2.totals.json<br>TC-047803 → TD-TC-047803.json<br>TC-047804 → TD-TC-047804.step1.balance-inquiry.json, TD-TC-047804.step2.totals.json<br>TC-047806 → TD-TC-047806.json<br>TC-047807 → TD-TC-047807.step1.balance-inquiry.json, TD-TC-047807.step2.totals.json<br>TC-047809 → TD-TC-047809.json<br>TC-047810 → TD-TC-047810.step1.balance-inquiry.json, TD-TC-047810.step2.totals.json<br>TC-047812 → TD-TC-047812.json<br>TC-047813 → TD-TC-047813.step1.balance-inquiry.json, TD-TC-047813.step2.totals.json<br>TC-047830 → TD-TC-047830.step1.purchase.json, TD-TC-047830.step2.reversal.json, TD-TC-047830.step3.reversal.json<br>TC-047833 → TD-TC-047833.step1.purchase.json, TD-TC-047833.step2.reversal.json, TD-TC-047833.step3.reversal.json<br>TC-047836 → TD-TC-047836.step1.purchase.json, TD-TC-047836.step2.reversal.json, TD-TC-047836.step3.reversal.json<br>TC-047838 → TD-TC-047838.step1.purchase.json, TD-TC-047838.step2.reversal.json, TD-TC-047838.step3.reversal.json<br>TC-047840 → TD-TC-047840.step1.purchase.json, TD-TC-047840.step2.reversal.json, TD-TC-047840.step3.reversal.json<br>TC-047842 → TD-TC-047842.step1.purchase.json, TD-TC-047842.step2.reversal.json, TD-TC-047842.step3.reversal.json<br>TC-047844 → TD-TC-047844.step1.purchase.json, TD-TC-047844.step2.reversal.json, TD-TC-047844.step3.reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-047463.<br><br>**Fix:** State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047464** (BR87_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-047464.step1.purchase.json`, `TD-TC-047464.step2.reversal.json`, `TD-TC-047464.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-047464.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567246775034492`**<br>• **Card Discretionary Block Data** = **`27102012061223202910`**<br>• **Encrypted PIN Block Data** = **`F77FC07EA3D0610E72FDE80DEB5D17A248AF`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474641`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-047464.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5567246775034492`**<br>• **Card Discretionary Block Data** = **`2710`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474641`**<br>• **Approval Number** = **`BBGVAA`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-047464.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`3UA2A3HU`**<br>• **Software Version** = **`3DDBAU92`**<br>• **Firmware Version** = **`ZTZTCW82`**<br>• **Sequence Number** = **`474642`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. ⚠️<br>• **Actual** = `step 2 expected_response` = `null` ⚠️<br>• **Expected** = State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 19](<../../../../30_11_11_full_run/acs_wic_ebt/test_cases/test_cases.jsonl#L19>)) → `step 2 expected_response`

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-047447 → TD-TC-047447.json<br>TC-047453 → TD-TC-047453.json<br>TC-047454 → TD-TC-047454.json<br>TC-047460 → TD-TC-047460.json<br>TC-047475 → TD-TC-047475.json<br>TC-047481 → TD-TC-047481.json<br>TC-047482 → TD-TC-047482.json<br>TC-047488 → TD-TC-047488.json<br>TC-047502 → TD-TC-047502.json<br>TC-047509 → TD-TC-047509.json<br>TC-047515 → TD-TC-047515.json<br>TC-047533 → TD-TC-047533.json<br>TC-047540 → TD-TC-047540.json<br>TC-047546 → TD-TC-047546.json<br>TC-047557 → TD-TC-047557.json<br>TC-047564 → TD-TC-047564.json<br>TC-047570 → TD-TC-047570.json<br>TC-047581 → TD-TC-047581.json<br>TC-047588 → TD-TC-047588.json<br>TC-047594 → TD-TC-047594.json<br>TC-047605 → TD-TC-047605.json<br>TC-047612 → TD-TC-047612.json<br>TC-047618 → TD-TC-047618.json<br>TC-047629 → TD-TC-047629.json<br>TC-047636 → TD-TC-047636.json<br>TC-047642 → TD-TC-047642.json<br>TC-047866 → TD-TC-047866.json<br>TC-047867 → TD-TC-047867.json<br>TC-047869 → TD-TC-047869.json<br>TC-047870 → TD-TC-047870.json<br>TC-047871 → TD-TC-047871.json<br>TC-047872 → TD-TC-047872.json<br>TC-047874 → TD-TC-047874.json<br>TC-047875 → TD-TC-047875.json<br>TC-047877 → TD-TC-047877.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047447** (BR87_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-047447.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5533790797786598`**<br>• **Card Discretionary Block Data** = **`28042010454877491510`**<br>• **Encrypted PIN Block Data** = **`775820AC9F2A77B1764CA0A0F77376EE9ACA`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`474471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/acs_wic_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-047879 → TD-TC-047879.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047879** (BR87_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-047879.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5567474697586825`**<br>• **Card Discretionary Block Data** = **`28102013320513541710`**<br>• **Encrypted PIN Block Data** = **`B2237B86985E54391500207FC23DD428F143`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`478791`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 372](<../../../../30_11_11_full_run/acs_wic_ebt/test_cases/test_cases.jsonl#L372>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A4 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3<br><br>**Recorded review:** `1dd9ee8d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 034 returned only for Visa Fleet EMV 2.0 / MC Enhanced Fleet EMV with I-049/18 = 2/3

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A5 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y<br><br>**Recorded review:** `be1f186d`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 038 returned only for MasterCard/Maestro with I-049/22 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A6 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 039 returned only when the request had I-049/26<br><br>**Recorded review:** `f7527314`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 039 returned only when the request had I-049/26

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A7 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 044 echoed only if I-049/25 = Y<br><br>**Recorded review:** `19ed9fba`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 044 echoed only if I-049/25 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A8 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 045 returned only if I-049/27 = Y<br><br>**Recorded review:** `e0c3d5e2`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 045 returned only if I-049/27 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A9 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 046 returned only if I-049/28 = Y<br><br>**Recorded review:** `d36792fa`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 046 returned only if I-049/28 = Y

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Additional Information response table (Segment 111 Table 049 trigger).**<br><br>Worklist main A10 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it.<br><br>**Action:** Table 047 returned only for Visa with I-049/30 in the request<br><br>**Recorded review:** `1ea4ad83`; **NEEDS_SME**; confidence `medium`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Additional Information response table (Segment 111 Table 049 trigger)`<br><br>**Step 2: What the test data sends / setup.** `Table 049 = 021C (sub-table 02 only) in TC-047605/047607/047608; Prompt Code 0073 (EBT)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): Opened TD-TC-047605/047607/047608.json - the rule is about data returned in the response, which a request cannot certify; the requests send no Table 049 sub-table that would trigger it. ⚠️<br><br>**Step 4: Action.** Table 047 returned only for Visa with I-049/30 in the request

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-047458`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): Opened TD-TC-047458.step1/step2; 073 is a valid Appendix E code (compendium p.274), the validator's 020 Credit does not fit an eWIC card, but the ATL105 eWIC Prompt Codes table (PDF p.118) lists 0086/8086, a card type absent from the compendium's Appendix E - BUYPASS must confirm the eWIC card type.<br><br>**Action:** validator expects Card Type 020 (Credit); ATL105 Chapter 10 eWIC Prompt Codes list Card Type 086<br><br>**Recorded review:** `d3f2b38e`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047458** (BR87_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-047458.step1.purchase.json`, `TD-TC-047458.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 1 purchase → Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 (Card Type 073 EBT food stamps)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): Opened TD-TC-047458.step1/step2; 073 is a valid Appendix E code (compendium p.274), the validator's 020 Credit does not fit an eWIC card, but the ATL105 eWIC Prompt Codes table (PDF p.118) lists 0086/8086, a card type absent from the compendium's Appendix E - BUYPASS must confirm the eWIC card type. ⚠️<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit); ATL105 Chapter 10 eWIC Prompt Codes list Card Type 086

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-047530`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): Opened TD-TC-047530.json and the test case; the Chapter 10 eWIC Prompt Codes table (PDF p.118) lists no Mail/Phone Reversal, so the transaction looks unsupported, but ATL105 does not state the host's decline for it - to confirm with BUYPASS.<br><br>**Action:** a decline justified by an ATL105 rule<br><br>**Recorded review:** `0da4ea54`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047530** (BR87_TS3_TC24)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 ACS WIC EBT card (transaction not supported) → declined<br>**File:** `TD-TC-047530.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `C073 Mail/Phone Reversal on ACS WIC EBT, expected Response Code 1` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): Opened TD-TC-047530.json and the test case; the Chapter 10 eWIC Prompt Codes table (PDF p.118) lists no Mail/Phone Reversal, so the transaction looks unsupported, but ATL105 does not state the host's decline for it - to confirm with BUYPASS. ⚠️<br><br>**Step 4: Action.** a decline justified by an ATL105 rule

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-047446`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): Opened TD-TC-047446.json; 073 is a valid Appendix E code (compendium p.274) and 020 Credit does not fit an eWIC card, while the Chapter 10 eWIC Prompt Codes (PDF p.118) use card type 086, which the compendium does not list - BUYPASS must confirm.<br><br>**Action:** validator expects Card Type 020 (Credit); ATL105 eWIC Prompt Codes list 0086<br><br>**Recorded review:** `75003fb9`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047446** (BR87_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047446.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → PromptCode`<br><br>**Step 2: What the test data sends / setup.** `0073 (Card Type 073 EBT food stamps)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): Opened TD-TC-047446.json; 073 is a valid Appendix E code (compendium p.274) and 020 Credit does not fit an eWIC card, while the Chapter 10 eWIC Prompt Codes (PDF p.118) use card type 086, which the compendium does not list - BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** validator expects Card Type 020 (Credit); ATL105 eWIC Prompt Codes list 0086

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-047463`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): Opened test case TC-047463 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME.<br><br>**Action:** one stated Response Code per step<br><br>**Recorded review:** `ea11364c`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047463** (BR87_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-047463.step1.purchase.json`, `TD-TC-047463.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test case → expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `tier INFER, value null; any of 0, 2` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): Opened test case TC-047463 and its two TD files (purchase then reversal); several acceptable response codes without a stated host setup - precedent G-14: NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code per step

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-047605`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): Opened TD-TC-047605.json; no compendium rule states the expiry format for entry mode 10 stored credentials (searched), so BUYPASS must confirm.<br><br>**Action:** expiry format for stored credentials as stated by BUYPASS<br><br>**Recorded review:** `ed529404`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047605** (BR87_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-047605.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → CardDiscretionaryBlockData`<br><br>**Step 2: What the test data sends / setup.** `0728 with Table 005 = 101 (Credential on File)` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): Opened TD-TC-047605.json; no compendium rule states the expiry format for entry mode 10 stored credentials (searched), so BUYPASS must confirm. ⚠️<br><br>**Step 4: Action.** expiry format for stored credentials as stated by BUYPASS

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Main**<br>`TC-047667`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C9 (30-11): Opened TD-TC-047667 step1/step2; the Segment 130 rules (rules --segment 130) only describe its layout, none says whether the completion must carry chip data.<br><br>**Action:** to confirm whether a completion of an EMV authorization needs chip data<br><br>**Recorded review:** `9cb95f18`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047667** (BR87_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-047667.step1.auth-only.json`, `TD-TC-047667.step2.completion.json`, `TD-TC-047667.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `(absent) - step 1 EMV Auth Only has Segment 130, step 2 completion has none` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): Opened TD-TC-047667 step1/step2; the Segment 130 rules (rules --segment 130) only describe its layout, none says whether the completion must carry chip data. ⚠️<br><br>**Step 4: Action.** to confirm whether a completion of an EMV authorization needs chip data

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-047667`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C10 (30-11): Opened TD-TC-047667 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion.<br><br>**Action:** to confirm whether the Authorization Only leaves an AO bucket after its completion<br><br>**Recorded review:** `23c00bb3`; **NEEDS_SME**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047667** (BR87_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-047667.step1.auth-only.json`, `TD-TC-047667.step2.completion.json`, `TD-TC-047667.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 totals → Segment 105 → CardLabel`<br><br>**Step 2: What the test data sends / setup.** `EF only; no AO bucket` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): Opened TD-TC-047667 steps 1-3; CODE-RULE-053 only says the grand total excludes AO, it does not decide whether an AO bucket is sent after the completion. ⚠️<br><br>**Step 4: Action.** to confirm whether the Authorization Only leaves an AO bucket after its completion

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-047487 → TD-TC-047487.step1.purchase.json, TD-TC-047487.step2.reversal.json<br>TC-047514 → TD-TC-047514.step1.purchase.json, TD-TC-047514.step2.reversal.json<br>TC-047545 → TD-TC-047545.step1.purchase.json, TD-TC-047545.step2.reversal.json<br>TC-047569 → TD-TC-047569.step1.purchase.json, TD-TC-047569.step2.reversal.json<br>TC-047593 → TD-TC-047593.step1.purchase.json, TD-TC-047593.step2.reversal.json<br>TC-047617 → TD-TC-047617.step1.purchase.json, TD-TC-047617.step2.reversal.json<br>TC-047641 → TD-TC-047641.step1.purchase.json, TD-TC-047641.step2.reversal.json<br>TC-047655 → TD-TC-047655.step1.auth-only.json, TD-TC-047655.step2.cancellation.json<br>TC-047657 → TD-TC-047657.step1.auth-only.json, TD-TC-047657.step2.completion.json<br>TC-047674 → TD-TC-047674.step1.auth-only.json, TD-TC-047674.step2.cancellation.json<br>TC-047676 → TD-TC-047676.step1.auth-only.json, TD-TC-047676.step2.completion.json<br>TC-047695 → TD-TC-047695.step1.auth-only.json, TD-TC-047695.step2.cancellation.json<br>TC-047697 → TD-TC-047697.step1.auth-only.json, TD-TC-047697.step2.completion.json<br>TC-047711 → TD-TC-047711.step1.auth-only.json, TD-TC-047711.step2.cancellation.json<br>TC-047713 → TD-TC-047713.step1.auth-only.json, TD-TC-047713.step2.completion.json<br>TC-047727 → TD-TC-047727.step1.auth-only.json, TD-TC-047727.step2.cancellation.json<br>TC-047729 → TD-TC-047729.step1.auth-only.json, TD-TC-047729.step2.completion.json<br>TC-047743 → TD-TC-047743.step1.auth-only.json, TD-TC-047743.step2.cancellation.json<br>TC-047745 → TD-TC-047745.step1.auth-only.json, TD-TC-047745.step2.completion.json<br>TC-047759 → TD-TC-047759.step1.auth-only.json, TD-TC-047759.step2.cancellation.json<br>TC-047761 → TD-TC-047761.step1.auth-only.json, TD-TC-047761.step2.completion.json<br>TC-047775 → TD-TC-047775.step1.auth-only.json, TD-TC-047775.step2.cancellation.json<br>TC-047777 → TD-TC-047777.step1.auth-only.json, TD-TC-047777.step2.completion.json<br>TC-047878 → TD-TC-047878.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047487** (BR87_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047487.step1.purchase.json`, `TD-TC-047487.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-047487.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-047459`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**'Different terminal' negative uses a generated terminal that is not set up at BUYPASS.**<br><br>Worklist main C6 (30-11): Opened TD-TC-047459.step1/step2; the reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats this generated terminal as an environment value, not a test data defect.<br><br>**Conclusion:** a second terminal assigned by BUYPASS at execution<br><br>**Recorded review:** `96aef593`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/acs_wic_ebt/ACS_WIC_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-047459** (BR87_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-047459.step1.purchase.json`, `TD-TC-047459.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 reversal → Segment 100 → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002 (step 1 JX41894821001)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C6 (30-11): Opened TD-TC-047459.step1/step2; the reversal deliberately uses a different generated Terminal Identifier as the single broken rule, and the recorded BA/dev decision (part D, C-07) treats this generated terminal as an environment value, not a test data defect.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** a second terminal assigned by BUYPASS at execution

</td>
</tr>
</tbody>
</table>
