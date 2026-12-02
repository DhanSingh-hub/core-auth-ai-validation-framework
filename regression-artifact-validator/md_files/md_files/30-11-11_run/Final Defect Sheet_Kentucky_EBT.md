# Run Set 30-11-2026: Defect Sheet (Kentucky EBT, ATL105 2026-4)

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

**Main:** [test_cases.jsonl](<../../../../30_11_11_full_run/kentucky_ebt/test_cases/test_cases.jsonl>) (372 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

**Main:** [test_data](<../../../../30_11_11_full_run/kentucky_ebt/test_data>) (593 files)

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

**Main:** `atl105-full-generated-8387c0b18e`

</td>
</tr>
<tr>
<td align="left" valign="top">

Run key

</td>
<td align="left" valign="top">

**Main:** `kentucky_ebt:main:20261130-222415-7ae5a0` (status `finalized`)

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

**Main:** [Kentucky_EBT_Defect_Demo_Sheet.md](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md>) · easy-read: [Kentucky_EBT_Defect_Sheet_Easy_Read.md](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md>)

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

8-12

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

13-24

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

25-27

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

§ Main: all 12 finalized easy-read defect cards

</td>
<td align="left" valign="top">

1-12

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

13-24

</td>
</tr>
<tr>
<td align="left" valign="top">

Recorded rejected findings (3 results)

</td>
<td align="left" valign="top">

25-27

</td>
</tr>
<tr>
<td align="left" valign="top">

Other recorded reviews

</td>
<td align="left" valign="top">

3 COMPLIANT, 0 RESOLVED_BY_V2026_5 and 6 CONFIRMED / NEW_DEFECT results; 6 kind(s) of value awaited from the client or at run time remain in the linked technical reports - awaited values are not data defects

</td>
</tr>
<tr>
<td align="left" valign="top">

Review scope (1 × report parts)

</td>
<td align="left" valign="top">

Generated from the finalized batch(es) `kentucky_ebt@20261130-222415-7ae5a0`. This human-readable sheet uses those reports; it does not change the deterministic reports. ATL105 v2026-5 is the rule reference; manual-check PDF pages retain their stated edition. The reference final sheet supplies the layout only, not its old TCs, counts or findings. A confirmed example does not confirm every other TC in its group (G-16). Negative-test target violations and declared awaiting values are not automatically defects.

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

**32 TCs** (Main)<br>TC-045247 → TD-TC-045247.step1.purchase.json, TD-TC-045247.step2.reversal.json<br>TC-045248 → TD-TC-045248.step1.purchase.json, TD-TC-045248.step2.reversal.json<br>TC-045252 → TD-TC-045252.step1.purchase.json, TD-TC-045252.step2.reversal.json<br>TC-045253 → TD-TC-045253.step1.purchase.json, TD-TC-045253.step2.reversal.json, TD-TC-045253.step3.totals.json<br>TC-045271 → TD-TC-045271.step1.purchase.json, TD-TC-045271.step2.reversal.json<br>TC-045272 → TD-TC-045272.step1.purchase.json, TD-TC-045272.step2.reversal.json<br>TC-045276 → TD-TC-045276.step1.purchase.json, TD-TC-045276.step2.reversal.json<br>TC-045277 → TD-TC-045277.step1.purchase.json, TD-TC-045277.step2.reversal.json, TD-TC-045277.step3.totals.json<br>TC-045295 → TD-TC-045295.step1.purchase.json, TD-TC-045295.step2.reversal.json<br>TC-045296 → TD-TC-045296.step1.purchase.json, TD-TC-045296.step2.reversal.json<br>TC-045299 → TD-TC-045299.step1.purchase.json, TD-TC-045299.step2.reversal.json<br>TC-045300 → TD-TC-045300.step1.purchase.json, TD-TC-045300.step2.reversal.json, TD-TC-045300.step3.totals.json<br>TC-045405 → TD-TC-045405.step1.auth-only.json, TD-TC-045405.step2.cancellation.json<br>TC-045406 → TD-TC-045406.step1.auth-only.json, TD-TC-045406.step2.cancellation.json<br>TC-045409 → TD-TC-045409.step1.auth-only.json, TD-TC-045409.step2.cancellation.json<br>TC-045411 → TD-TC-045411.step1.auth-only.json, TD-TC-045411.step2.completion.json, TD-TC-045411.step3.reversal.json<br>TC-045414 → TD-TC-045414.step1.auth-only.json, TD-TC-045414.step2.cancellation.json, TD-TC-045414.step3.cancellation.json<br>TC-045415 → TD-TC-045415.step1.auth-only.json, TD-TC-045415.step2.cancellation.json, TD-TC-045415.step3.totals.json<br>TC-045421 → TD-TC-045421.step1.auth-only.json, TD-TC-045421.step2.cancellation.json<br>TC-045422 → TD-TC-045422.step1.auth-only.json, TD-TC-045422.step2.cancellation.json<br>TC-045425 → TD-TC-045425.step1.auth-only.json, TD-TC-045425.step2.cancellation.json<br>TC-045427 → TD-TC-045427.step1.auth-only.json, TD-TC-045427.step2.completion.json, TD-TC-045427.step3.reversal.json<br>TC-045430 → TD-TC-045430.step1.auth-only.json, TD-TC-045430.step2.cancellation.json, TD-TC-045430.step3.cancellation.json<br>TC-045431 → TD-TC-045431.step1.auth-only.json, TD-TC-045431.step2.cancellation.json, TD-TC-045431.step3.totals.json<br>TC-045437 → TD-TC-045437.step1.auth-only.json, TD-TC-045437.step2.cancellation.json<br>TC-045438 → TD-TC-045438.step1.auth-only.json, TD-TC-045438.step2.cancellation.json<br>TC-045441 → TD-TC-045441.step1.auth-only.json, TD-TC-045441.step2.cancellation.json<br>TC-045443 → TD-TC-045443.step1.auth-only.json, TD-TC-045443.step2.completion.json, TD-TC-045443.step3.reversal.json<br>TC-045446 → TD-TC-045446.step1.auth-only.json, TD-TC-045446.step2.cancellation.json, TD-TC-045446.step3.cancellation.json<br>TC-045447 → TD-TC-045447.step1.auth-only.json, TD-TC-045447.step2.cancellation.json, TD-TC-045447.step3.totals.json<br>TC-045519 → TD-TC-045519.step1.purchase.json, TD-TC-045519.step2.reversal.json, TD-TC-045519.step3.reversal.json<br>TC-045521 → TD-TC-045521.step1.purchase.json, TD-TC-045521.step2.reversal.json, TD-TC-045521.step3.reversal.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on steps send the keyed card's expiry as MMYY instead of YYMM)<br>`D-16`

</td>
<td align="left" valign="top">

**Follow-on steps send the keyed card's expiry as MMYY instead of YYMM.**<br><br>Note: test_data_meta/TD-TC-045247.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1030' (October 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3010'; the file repeats '1030', which read as YYMM is month '30' - not a valid month.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** 3010 (YYMM, as the sidecar's own replaceWith states)<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.92** (printed 10-15), Section 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=92>)<br>
**ATL105 2026-3, PDF p.79** (printed 10-2), Section 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=79>)<br>
**ATL105 2026-3, PDF p.364** (printed 13-31): definition of Element 12 Card Discretionary Block Data (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=364>)<br>
**Compendium p.59**: Element 12 Card Discretionary Block Data, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=59>)<br><br>
**Detailed report:** [Main defect 1](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p1>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045247** (BR81_TS5_TC10)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045247.step1.purchase.json`, `TD-TC-045247.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045247.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5532432217482174`**<br>• **Card Discretionary Block Data** = **`1030`**<br>• **Encrypted PIN Block Data** = **`BC26BFB48562ED39C4FD73D363E480C090E6`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`452471`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 2 file: `TD-TC-045247.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5532432217482174`**<br>• **Card Discretionary Block Data** = **`1030`** ❌<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`B8JRUT`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`011`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Note: test_data_meta/TD-TC-045247.step2.reversal.meta.json declares CardDiscretionaryBlockData as a awaiting_client_value stand-in, but this check does not depend on the substituted value, so the finding stands (the delivery contract requires stand-ins to be format-valid). Step 2 is a reversal of step 1, a keyed card whose expiry is MMYY '1030' (October 2030). A follow-on transaction sends the stored card data as Account Number = YYMM, i.e. '3010'; the file repeats '1030', which read as YYMM is month '30' - not a valid month. ❌<br>• **Actual** = `1030` ❌<br>• **Expected** = `CardDiscretionaryBlockData` = `3010` - the expiry as YYMM (the original's MMYY `1030` with month and year swapped), as every follow-on transaction sends it.<br><br>**Corrected version.** 3010 (YYMM, as the sidecar's own replaceWith states)<br><br>**Check by hand:** step 2, [TD-TC-045247.step2.reversal.json line 15](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045247.step2.reversal.json#L15>) → Standard Message Data Segment (Segment 100) → `CardDiscretionaryBlockData` - this is Element 12 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**16 TCs** (Main)<br>TC-045346 → TD-TC-045346.step1.auth-only.json, TD-TC-045346.step2.completion.json, TD-TC-045346.step3.totals.json<br>TC-045347 → TD-TC-045347.step1.auth-only.json, TD-TC-045347.step2.totals.json<br>TC-045365 → TD-TC-045365.step1.auth-only.json, TD-TC-045365.step2.completion.json, TD-TC-045365.step3.totals.json<br>TC-045366 → TD-TC-045366.step1.auth-only.json, TD-TC-045366.step2.totals.json<br>TC-045384 → TD-TC-045384.step1.auth-only.json, TD-TC-045384.step2.completion.json, TD-TC-045384.step3.totals.json<br>TC-045385 → TD-TC-045385.step1.auth-only.json, TD-TC-045385.step2.totals.json<br>TC-045400 → TD-TC-045400.step1.auth-only.json, TD-TC-045400.step2.completion.json, TD-TC-045400.step3.totals.json<br>TC-045401 → TD-TC-045401.step1.auth-only.json, TD-TC-045401.step2.totals.json<br>TC-045416 → TD-TC-045416.step1.auth-only.json, TD-TC-045416.step2.completion.json, TD-TC-045416.step3.totals.json<br>TC-045417 → TD-TC-045417.step1.auth-only.json, TD-TC-045417.step2.totals.json<br>TC-045432 → TD-TC-045432.step1.auth-only.json, TD-TC-045432.step2.completion.json, TD-TC-045432.step3.totals.json<br>TC-045433 → TD-TC-045433.step1.auth-only.json, TD-TC-045433.step2.totals.json<br>TC-045448 → TD-TC-045448.step1.auth-only.json, TD-TC-045448.step2.completion.json, TD-TC-045448.step3.totals.json<br>TC-045449 → TD-TC-045449.step1.auth-only.json, TD-TC-045449.step2.totals.json<br>TC-045464 → TD-TC-045464.step1.auth-only.json, TD-TC-045464.step2.completion.json, TD-TC-045464.step3.totals.json<br>TC-045465 → TD-TC-045465.step1.auth-only.json, TD-TC-045465.step2.totals.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals Request does not match the transactions of the flow)<br>`D-01`

</td>
<td align="left" valign="top">

**Totals Request does not match the transactions of the flow.**<br><br>Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000.<br><br>**Review:** ❌ confirmed for this example (medium confidence); the other listed TCs were not reviewed one by one.<br><br>**Fix:** the 1500 Purchase/Capture adds +count/+amount: amount 00001500<br><br>**Specification check:**<br>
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
**Detailed report:** [Main defect 2](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p2>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045346** (BR81_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-045346.step1.auth-only.json`, `TD-TC-045346.step2.completion.json`, `TD-TC-045346.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045346.step1.auth-only.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `3` + `073`<br>• **Account Number** = **`5561207312255111`**<br>• **Card Discretionary Block Data** = **`31062018941581238510`**<br>• **Encrypted PIN Block Data** = **`0A386F8BD6AD087E870B9C0A31138D02FA66`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`453461`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-045346.step2.completion.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5561207312255111`**<br>• **Card Discretionary Block Data** = **`3106`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`453461`**<br>• **Approval Number** = **`P8JB0D`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-045346.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`F6C7680E`**<br>• **Software Version** = **`CJOJFR3U`**<br>• **Firmware Version** = **`LBDFXY0K`**<br>• **Sequence Number** = **`453462`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`** ❌<br>• **Card Label** = **`EF  `**<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00000000`** ❌<br><br>**What is wrong.** Section 9.2 counts each approved transaction into its card bucket: step 1 auth only $15.00: Authorization Only - AO bucket, not in the grand total; step 2 completion $15.00: count +1, amount +$15.00. Card Type Total Amount should be 00001500 ($15.00), the file has 00000000; Grand Total should be 00001500, the file has 00000000. ❌<br>• **Actual** = `count 00001, amount 00000000, grand total 00000000` ❌<br>• **Expected** = Count 00001, amount 00001500, grand total 00001500<br><br>**Corrected version.** the 1500 Purchase/Capture adds +count/+amount: amount 00001500<br><br>**Check by hand:** step 3, [TD-TC-045346.step3.totals.json line 5](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045346.step3.totals.json#L5>) → Totals Data Segment (Segment 105)

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**81 TCs** (Main)<br>TC-045138 → TD-TC-045138.step1.purchase.json, TD-TC-045138.step2.reversal.json<br>TC-045165 → TD-TC-045165.step1.purchase.json, TD-TC-045165.step2.reversal.json<br>TC-045166 → TD-TC-045166.step1.purchase.json, TD-TC-045166.step2.reversal.json<br>TC-045192 → TD-TC-045192.step1.purchase.json, TD-TC-045192.step2.reversal.json<br>TC-045193 → TD-TC-045193.step1.purchase.json, TD-TC-045193.step2.reversal.json<br>TC-045208 → TD-TC-045208.json<br>TC-045209 → TD-TC-045209.json<br>TC-045223 → TD-TC-045223.step1.purchase.json, TD-TC-045223.step2.reversal.json<br>TC-045224 → TD-TC-045224.step1.purchase.json, TD-TC-045224.step2.reversal.json<br>TC-045247 → TD-TC-045247.step1.purchase.json, TD-TC-045247.step2.reversal.json<br>TC-045248 → TD-TC-045248.step1.purchase.json, TD-TC-045248.step2.reversal.json<br>TC-045271 → TD-TC-045271.step1.purchase.json, TD-TC-045271.step2.reversal.json<br>TC-045272 → TD-TC-045272.step1.purchase.json, TD-TC-045272.step2.reversal.json<br>TC-045295 → TD-TC-045295.step1.purchase.json, TD-TC-045295.step2.reversal.json<br>TC-045296 → TD-TC-045296.step1.purchase.json, TD-TC-045296.step2.reversal.json<br>TC-045319 → TD-TC-045319.step1.purchase.json, TD-TC-045319.step2.reversal.json<br>TC-045320 → TD-TC-045320.step1.purchase.json, TD-TC-045320.step2.reversal.json<br>TC-045333 → TD-TC-045333.step1.auth-only.json, TD-TC-045333.step2.cancellation.json<br>TC-045334 → TD-TC-045334.step1.auth-only.json, TD-TC-045334.step2.cancellation.json<br>TC-045335 → TD-TC-045335.step1.auth-only.json, TD-TC-045335.step2.completion.json<br>TC-045336 → TD-TC-045336.step1.auth-only.json, TD-TC-045336.step2.completion.json<br>TC-045344 → TD-TC-045344.step1.auth-only.json, TD-TC-045344.step2.cancellation.json, TD-TC-045344.step3.cancellation.json<br>TC-045349 → TD-TC-045349.step1.auth-only.json, TD-TC-045349.step2.completion.json<br>TC-045352 → TD-TC-045352.step1.auth-only.json, TD-TC-045352.step2.cancellation.json<br>TC-045353 → TD-TC-045353.step1.auth-only.json, TD-TC-045353.step2.cancellation.json<br>TC-045354 → TD-TC-045354.step1.auth-only.json, TD-TC-045354.step2.completion.json<br>TC-045355 → TD-TC-045355.step1.auth-only.json, TD-TC-045355.step2.completion.json<br>TC-045363 → TD-TC-045363.step1.auth-only.json, TD-TC-045363.step2.cancellation.json, TD-TC-045363.step3.cancellation.json<br>TC-045368 → TD-TC-045368.step1.auth-only.json, TD-TC-045368.step2.completion.json<br>TC-045373 → TD-TC-045373.step1.auth-only.json, TD-TC-045373.step2.cancellation.json<br>TC-045374 → TD-TC-045374.step1.auth-only.json, TD-TC-045374.step2.cancellation.json<br>TC-045375 → TD-TC-045375.step1.auth-only.json, TD-TC-045375.step2.completion.json<br>TC-045376 → TD-TC-045376.step1.auth-only.json, TD-TC-045376.step2.completion.json<br>TC-045382 → TD-TC-045382.step1.auth-only.json, TD-TC-045382.step2.cancellation.json, TD-TC-045382.step3.cancellation.json<br>TC-045386 → TD-TC-045386.step1.auth-only.json, TD-TC-045386.step2.completion.json<br>TC-045389 → TD-TC-045389.step1.auth-only.json, TD-TC-045389.step2.cancellation.json<br>TC-045390 → TD-TC-045390.step1.auth-only.json, TD-TC-045390.step2.cancellation.json<br>TC-045391 → TD-TC-045391.step1.auth-only.json, TD-TC-045391.step2.completion.json<br>TC-045392 → TD-TC-045392.step1.auth-only.json, TD-TC-045392.step2.completion.json<br>TC-045398 → TD-TC-045398.step1.auth-only.json, TD-TC-045398.step2.cancellation.json, TD-TC-045398.step3.cancellation.json<br>TC-045402 → TD-TC-045402.step1.auth-only.json, TD-TC-045402.step2.completion.json<br>TC-045405 → TD-TC-045405.step1.auth-only.json, TD-TC-045405.step2.cancellation.json<br>TC-045406 → TD-TC-045406.step1.auth-only.json, TD-TC-045406.step2.cancellation.json<br>TC-045407 → TD-TC-045407.step1.auth-only.json, TD-TC-045407.step2.completion.json<br>TC-045408 → TD-TC-045408.step1.auth-only.json, TD-TC-045408.step2.completion.json<br>TC-045414 → TD-TC-045414.step1.auth-only.json, TD-TC-045414.step2.cancellation.json, TD-TC-045414.step3.cancellation.json<br>TC-045418 → TD-TC-045418.step1.auth-only.json, TD-TC-045418.step2.completion.json<br>TC-045421 → TD-TC-045421.step1.auth-only.json, TD-TC-045421.step2.cancellation.json<br>TC-045422 → TD-TC-045422.step1.auth-only.json, TD-TC-045422.step2.cancellation.json<br>TC-045423 → TD-TC-045423.step1.auth-only.json, TD-TC-045423.step2.completion.json<br>TC-045424 → TD-TC-045424.step1.auth-only.json, TD-TC-045424.step2.completion.json<br>TC-045430 → TD-TC-045430.step1.auth-only.json, TD-TC-045430.step2.cancellation.json, TD-TC-045430.step3.cancellation.json<br>TC-045434 → TD-TC-045434.step1.auth-only.json, TD-TC-045434.step2.completion.json<br>TC-045437 → TD-TC-045437.step1.auth-only.json, TD-TC-045437.step2.cancellation.json<br>TC-045438 → TD-TC-045438.step1.auth-only.json, TD-TC-045438.step2.cancellation.json<br>TC-045439 → TD-TC-045439.step1.auth-only.json, TD-TC-045439.step2.completion.json<br>TC-045440 → TD-TC-045440.step1.auth-only.json, TD-TC-045440.step2.completion.json<br>TC-045446 → TD-TC-045446.step1.auth-only.json, TD-TC-045446.step2.cancellation.json, TD-TC-045446.step3.cancellation.json<br>TC-045450 → TD-TC-045450.step1.auth-only.json, TD-TC-045450.step2.completion.json<br>TC-045453 → TD-TC-045453.step1.auth-only.json, TD-TC-045453.step2.cancellation.json<br>TC-045454 → TD-TC-045454.step1.auth-only.json, TD-TC-045454.step2.cancellation.json<br>TC-045455 → TD-TC-045455.step1.auth-only.json, TD-TC-045455.step2.completion.json<br>TC-045456 → TD-TC-045456.step1.auth-only.json, TD-TC-045456.step2.completion.json<br>TC-045462 → TD-TC-045462.step1.auth-only.json, TD-TC-045462.step2.cancellation.json, TD-TC-045462.step3.cancellation.json<br>TC-045466 → TD-TC-045466.step1.auth-only.json, TD-TC-045466.step2.completion.json<br>TC-045509 → TD-TC-045509.step1.purchase.json, TD-TC-045509.step2.reversal.json, TD-TC-045509.step3.reversal.json<br>TC-045512 → TD-TC-045512.step1.purchase.json, TD-TC-045512.step2.reversal.json, TD-TC-045512.step3.reversal.json<br>TC-045515 → TD-TC-045515.step1.purchase.json, TD-TC-045515.step2.reversal.json, TD-TC-045515.step3.reversal.json<br>TC-045517 → TD-TC-045517.step1.purchase.json, TD-TC-045517.step2.reversal.json, TD-TC-045517.step3.reversal.json<br>TC-045519 → TD-TC-045519.step1.purchase.json, TD-TC-045519.step2.reversal.json, TD-TC-045519.step3.reversal.json<br>TC-045521 → TD-TC-045521.step1.purchase.json, TD-TC-045521.step2.reversal.json, TD-TC-045521.step3.reversal.json<br>TC-045523 → TD-TC-045523.step1.purchase.json, TD-TC-045523.step2.reversal.json, TD-TC-045523.step3.reversal.json<br>TC-045545 → TD-TC-045545.json<br>TC-045546 → TD-TC-045546.json<br>TC-045547 → TD-TC-045547.json<br>TC-045548 → TD-TC-045548.json<br>TC-045549 → TD-TC-045549.json<br>TC-045550 → TD-TC-045550.json<br>TC-045551 → TD-TC-045551.json<br>TC-045556 → TD-TC-045556.json<br>TC-045558 → TD-TC-045558.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Other negative tests that break a second rule besides the one under test))<br>`D-09`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Other negative tests that break a second rule besides the one under test).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-045137.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 3](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p3>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045138** (BR81_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-045138.step1.purchase.json`, `TD-TC-045138.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045138.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5560969905179914`**<br>• **Card Discretionary Block Data** = **`31112016232217778210`**<br>• **Encrypted PIN Block Data** = **`972C15CA9330769D1EC6E5A7FA1DFDF5C55A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-045138.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560969905179914`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451381`**<br>• **Approval Number** = **`3I6G9B`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-045138.step1.purchase.json line 10](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045138.step1.purchase.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**8 TCs** (Main)<br>TC-045295 → TD-TC-045295.step1.purchase.json, TD-TC-045295.step2.reversal.json<br>TC-045296 → TD-TC-045296.step1.purchase.json, TD-TC-045296.step2.reversal.json<br>TC-045437 → TD-TC-045437.step1.auth-only.json, TD-TC-045437.step2.cancellation.json<br>TC-045438 → TD-TC-045438.step1.auth-only.json, TD-TC-045438.step2.cancellation.json<br>TC-045439 → TD-TC-045439.step1.auth-only.json, TD-TC-045439.step2.completion.json<br>TC-045440 → TD-TC-045440.step1.auth-only.json, TD-TC-045440.step2.completion.json<br>TC-045446 → TD-TC-045446.step1.auth-only.json, TD-TC-045446.step2.cancellation.json, TD-TC-045446.step3.cancellation.json<br>TC-045450 → TD-TC-045450.step1.auth-only.json, TD-TC-045450.step2.completion.json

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
**Detailed report:** [Main defect 4](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p4>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045295** (BR81_TS7_TC10)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045295.step1.purchase.json`, `TD-TC-045295.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045295.step1.purchase.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`108`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5565616149390394`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Encrypted PIN Block Data** = **`1216F5519901FDA894F9A3EE23DF0FE84E67`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`452951`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**Step 2 file: `TD-TC-045295.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5565616149390394`**<br>• **Card Discretionary Block Data** = **`0528`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`000002`**<br>• **Approval Number** = **`DINN5C`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`064`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-045295.step1.purchase.json line 27](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045295.step1.purchase.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**286 TCs** (Main)<br>TC-045126 → TD-TC-045126.json<br>TC-045127 → TD-TC-045127.json<br>TC-045128 → TD-TC-045128.json<br>TC-045129 → TD-TC-045129.json<br>TC-045130 → TD-TC-045130.json<br>TC-045131 → TD-TC-045131.json<br>TC-045132 → TD-TC-045132.json<br>TC-045133 → TD-TC-045133.json<br>TC-045134 → TD-TC-045134.json<br>TC-045135 → TD-TC-045135.json<br>TC-045136 → TD-TC-045136.json<br>TC-045139 → TD-TC-045139.json<br>TC-045140 → TD-TC-045140.json<br>TC-045141 → TD-TC-045141.json<br>TC-045142 → TD-TC-045142.step1.purchase.json, TD-TC-045142.step2.reversal.json<br>TC-045143 → TD-TC-045143.step1.purchase.json, TD-TC-045143.step2.reversal.json, TD-TC-045143.step3.totals.json<br>TC-045144 → TD-TC-045144.step1.purchase.json, TD-TC-045144.step2.totals.json<br>TC-045145 → TD-TC-045145.json<br>TC-045146 → TD-TC-045146.json<br>TC-045147 → TD-TC-045147.json<br>TC-045148 → TD-TC-045148.json<br>TC-045149 → TD-TC-045149.json<br>TC-045150 → TD-TC-045150.json<br>TC-045152 → TD-TC-045152.json<br>TC-045153 → TD-TC-045153.json<br>TC-045154 → TD-TC-045154.json<br>TC-045155 → TD-TC-045155.json<br>TC-045156 → TD-TC-045156.json<br>TC-045157 → TD-TC-045157.json<br>TC-045158 → TD-TC-045158.json<br>TC-045159 → TD-TC-045159.json<br>TC-045160 → TD-TC-045160.json<br>TC-045161 → TD-TC-045161.json<br>TC-045162 → TD-TC-045162.json<br>TC-045163 → TD-TC-045163.json<br>TC-045164 → TD-TC-045164.json<br>TC-045167 → TD-TC-045167.json<br>TC-045168 → TD-TC-045168.json<br>TC-045169 → TD-TC-045169.json<br>TC-045170 → TD-TC-045170.json<br>TC-045171 → TD-TC-045171.step1.purchase.json, TD-TC-045171.step2.reversal.json<br>TC-045172 → TD-TC-045172.step1.purchase.json, TD-TC-045172.step2.reversal.json, TD-TC-045172.step3.totals.json<br>TC-045173 → TD-TC-045173.step1.purchase.json, TD-TC-045173.step2.totals.json<br>TC-045174 → TD-TC-045174.json<br>TC-045175 → TD-TC-045175.json<br>TC-045176 → TD-TC-045176.json<br>TC-045177 → TD-TC-045177.json<br>TC-045179 → TD-TC-045179.json<br>TC-045180 → TD-TC-045180.step1.purchase.json, TD-TC-045180.step2.reversal.json<br>TC-045181 → TD-TC-045181.json<br>TC-045183 → TD-TC-045183.json<br>TC-045184 → TD-TC-045184.json<br>TC-045185 → TD-TC-045185.json<br>TC-045186 → TD-TC-045186.json<br>TC-045188 → TD-TC-045188.json<br>TC-045189 → TD-TC-045189.json<br>TC-045190 → TD-TC-045190.json<br>TC-045191 → TD-TC-045191.json<br>TC-045194 → TD-TC-045194.json<br>TC-045196 → TD-TC-045196.json<br>TC-045197 → TD-TC-045197.step1.purchase.json, TD-TC-045197.step2.reversal.json<br>TC-045198 → TD-TC-045198.step1.purchase.json, TD-TC-045198.step2.reversal.json, TD-TC-045198.step3.totals.json<br>TC-045199 → TD-TC-045199.step1.purchase.json, TD-TC-045199.step2.totals.json<br>TC-045201 → TD-TC-045201.json<br>TC-045202 → TD-TC-045202.json<br>TC-045205 → TD-TC-045205.json<br>TC-045206 → TD-TC-045206.json<br>TC-045207 → TD-TC-045207.json<br>TC-045210 → TD-TC-045210.json<br>TC-045211 → TD-TC-045211.json<br>TC-045212 → TD-TC-045212.json<br>TC-045214 → TD-TC-045214.json<br>TC-045215 → TD-TC-045215.json<br>TC-045216 → TD-TC-045216.json<br>TC-045217 → TD-TC-045217.json<br>TC-045219 → TD-TC-045219.json<br>TC-045220 → TD-TC-045220.json<br>TC-045221 → TD-TC-045221.json<br>TC-045222 → TD-TC-045222.json<br>TC-045225 → TD-TC-045225.json<br>TC-045227 → TD-TC-045227.json<br>TC-045228 → TD-TC-045228.step1.purchase.json, TD-TC-045228.step2.reversal.json<br>TC-045229 → TD-TC-045229.step1.purchase.json, TD-TC-045229.step2.reversal.json, TD-TC-045229.step3.totals.json<br>TC-045230 → TD-TC-045230.step1.purchase.json, TD-TC-045230.step2.totals.json<br>TC-045232 → TD-TC-045232.json<br>TC-045233 → TD-TC-045233.json<br>TC-045236 → TD-TC-045236.json<br>TC-045238 → TD-TC-045238.json<br>TC-045239 → TD-TC-045239.json<br>TC-045240 → TD-TC-045240.json<br>TC-045241 → TD-TC-045241.json<br>TC-045243 → TD-TC-045243.json<br>TC-045244 → TD-TC-045244.json<br>TC-045245 → TD-TC-045245.json<br>TC-045246 → TD-TC-045246.json<br>TC-045249 → TD-TC-045249.json<br>TC-045251 → TD-TC-045251.json<br>TC-045252 → TD-TC-045252.step1.purchase.json, TD-TC-045252.step2.reversal.json<br>TC-045253 → TD-TC-045253.step1.purchase.json, TD-TC-045253.step2.reversal.json, TD-TC-045253.step3.totals.json<br>TC-045254 → TD-TC-045254.step1.purchase.json, TD-TC-045254.step2.totals.json<br>TC-045256 → TD-TC-045256.json<br>TC-045257 → TD-TC-045257.json<br>TC-045260 → TD-TC-045260.json<br>TC-045262 → TD-TC-045262.json<br>TC-045263 → TD-TC-045263.json<br>TC-045264 → TD-TC-045264.json<br>TC-045265 → TD-TC-045265.json<br>TC-045267 → TD-TC-045267.json<br>TC-045268 → TD-TC-045268.json<br>TC-045269 → TD-TC-045269.json<br>TC-045270 → TD-TC-045270.json<br>TC-045273 → TD-TC-045273.json<br>TC-045275 → TD-TC-045275.json<br>TC-045276 → TD-TC-045276.step1.purchase.json, TD-TC-045276.step2.reversal.json<br>TC-045277 → TD-TC-045277.step1.purchase.json, TD-TC-045277.step2.reversal.json, TD-TC-045277.step3.totals.json<br>TC-045278 → TD-TC-045278.step1.purchase.json, TD-TC-045278.step2.totals.json<br>TC-045280 → TD-TC-045280.json<br>TC-045281 → TD-TC-045281.json<br>TC-045284 → TD-TC-045284.json<br>TC-045286 → TD-TC-045286.json<br>TC-045287 → TD-TC-045287.json<br>TC-045288 → TD-TC-045288.json<br>TC-045289 → TD-TC-045289.json<br>TC-045291 → TD-TC-045291.json<br>TC-045292 → TD-TC-045292.json<br>TC-045293 → TD-TC-045293.json<br>TC-045294 → TD-TC-045294.json<br>TC-045297 → TD-TC-045297.json<br>TC-045298 → TD-TC-045298.json<br>TC-045299 → TD-TC-045299.step1.purchase.json, TD-TC-045299.step2.reversal.json<br>TC-045300 → TD-TC-045300.step1.purchase.json, TD-TC-045300.step2.reversal.json, TD-TC-045300.step3.totals.json<br>TC-045301 → TD-TC-045301.step1.purchase.json, TD-TC-045301.step2.totals.json<br>TC-045302 → TD-TC-045302.json<br>TC-045303 → TD-TC-045303.json<br>TC-045307 → TD-TC-045307.json<br>TC-045308 → TD-TC-045308.json<br>TC-045310 → TD-TC-045310.json<br>TC-045311 → TD-TC-045311.json<br>TC-045312 → TD-TC-045312.json<br>TC-045313 → TD-TC-045313.json<br>TC-045315 → TD-TC-045315.json<br>TC-045316 → TD-TC-045316.json<br>TC-045317 → TD-TC-045317.json<br>TC-045318 → TD-TC-045318.json<br>TC-045321 → TD-TC-045321.json<br>TC-045323 → TD-TC-045323.json<br>TC-045324 → TD-TC-045324.step1.purchase.json, TD-TC-045324.step2.reversal.json<br>TC-045325 → TD-TC-045325.step1.purchase.json, TD-TC-045325.step2.reversal.json, TD-TC-045325.step3.totals.json<br>TC-045326 → TD-TC-045326.step1.purchase.json, TD-TC-045326.step2.totals.json<br>TC-045328 → TD-TC-045328.json<br>TC-045329 → TD-TC-045329.json<br>TC-045332 → TD-TC-045332.json<br>TC-045337 → TD-TC-045337.step1.auth-only.json, TD-TC-045337.step2.cancellation.json<br>TC-045338 → TD-TC-045338.step1.auth-only.json, TD-TC-045338.step2.completion.json<br>TC-045339 → TD-TC-045339.step1.auth-only.json, TD-TC-045339.step2.completion.json, TD-TC-045339.step3.reversal.json<br>TC-045340 → TD-TC-045340.step1.auth-only.json, TD-TC-045340.step2.completion.json<br>TC-045341 → TD-TC-045341.step1.auth-only.json, TD-TC-045341.step2.completion.json<br>TC-045342 → TD-TC-045342.step1.auth-only.json, TD-TC-045342.step2.completion.json<br>TC-045343 → TD-TC-045343.step1.auth-only.json, TD-TC-045343.step2.completion.json<br>TC-045345 → TD-TC-045345.step1.auth-only.json, TD-TC-045345.step2.cancellation.json, TD-TC-045345.step3.totals.json<br>TC-045346 → TD-TC-045346.step1.auth-only.json, TD-TC-045346.step2.completion.json, TD-TC-045346.step3.totals.json<br>TC-045347 → TD-TC-045347.step1.auth-only.json, TD-TC-045347.step2.totals.json<br>TC-045348 → TD-TC-045348.json<br>TC-045351 → TD-TC-045351.json<br>TC-045356 → TD-TC-045356.step1.auth-only.json, TD-TC-045356.step2.cancellation.json<br>TC-045357 → TD-TC-045357.step1.auth-only.json, TD-TC-045357.step2.completion.json<br>TC-045358 → TD-TC-045358.step1.auth-only.json, TD-TC-045358.step2.completion.json, TD-TC-045358.step3.reversal.json<br>TC-045359 → TD-TC-045359.step1.auth-only.json, TD-TC-045359.step2.completion.json<br>TC-045360 → TD-TC-045360.step1.auth-only.json, TD-TC-045360.step2.completion.json<br>TC-045361 → TD-TC-045361.step1.auth-only.json, TD-TC-045361.step2.completion.json<br>TC-045362 → TD-TC-045362.step1.auth-only.json, TD-TC-045362.step2.completion.json<br>TC-045364 → TD-TC-045364.step1.auth-only.json, TD-TC-045364.step2.cancellation.json, TD-TC-045364.step3.totals.json<br>TC-045365 → TD-TC-045365.step1.auth-only.json, TD-TC-045365.step2.completion.json, TD-TC-045365.step3.totals.json<br>TC-045366 → TD-TC-045366.step1.auth-only.json, TD-TC-045366.step2.totals.json<br>TC-045367 → TD-TC-045367.json<br>TC-045370 → TD-TC-045370.step1.auth-only.json, TD-TC-045370.step2.cancellation.json<br>TC-045371 → TD-TC-045371.step1.auth-only.json, TD-TC-045371.step2.completion.json<br>TC-045372 → TD-TC-045372.json<br>TC-045377 → TD-TC-045377.step1.auth-only.json, TD-TC-045377.step2.cancellation.json<br>TC-045378 → TD-TC-045378.step1.auth-only.json, TD-TC-045378.step2.completion.json<br>TC-045379 → TD-TC-045379.step1.auth-only.json, TD-TC-045379.step2.completion.json, TD-TC-045379.step3.reversal.json<br>TC-045380 → TD-TC-045380.step1.auth-only.json, TD-TC-045380.step2.completion.json<br>TC-045381 → TD-TC-045381.step1.auth-only.json, TD-TC-045381.step2.completion.json<br>TC-045383 → TD-TC-045383.step1.auth-only.json, TD-TC-045383.step2.cancellation.json, TD-TC-045383.step3.totals.json<br>TC-045384 → TD-TC-045384.step1.auth-only.json, TD-TC-045384.step2.completion.json, TD-TC-045384.step3.totals.json<br>TC-045385 → TD-TC-045385.step1.auth-only.json, TD-TC-045385.step2.totals.json<br>TC-045388 → TD-TC-045388.json<br>TC-045393 → TD-TC-045393.step1.auth-only.json, TD-TC-045393.step2.cancellation.json<br>TC-045394 → TD-TC-045394.step1.auth-only.json, TD-TC-045394.step2.completion.json<br>TC-045395 → TD-TC-045395.step1.auth-only.json, TD-TC-045395.step2.completion.json, TD-TC-045395.step3.reversal.json<br>TC-045396 → TD-TC-045396.step1.auth-only.json, TD-TC-045396.step2.completion.json<br>TC-045397 → TD-TC-045397.step1.auth-only.json, TD-TC-045397.step2.completion.json<br>TC-045399 → TD-TC-045399.step1.auth-only.json, TD-TC-045399.step2.cancellation.json, TD-TC-045399.step3.totals.json<br>TC-045400 → TD-TC-045400.step1.auth-only.json, TD-TC-045400.step2.completion.json, TD-TC-045400.step3.totals.json<br>TC-045401 → TD-TC-045401.step1.auth-only.json, TD-TC-045401.step2.totals.json<br>TC-045404 → TD-TC-045404.json<br>TC-045409 → TD-TC-045409.step1.auth-only.json, TD-TC-045409.step2.cancellation.json<br>TC-045410 → TD-TC-045410.step1.auth-only.json, TD-TC-045410.step2.completion.json<br>TC-045411 → TD-TC-045411.step1.auth-only.json, TD-TC-045411.step2.completion.json, TD-TC-045411.step3.reversal.json<br>TC-045412 → TD-TC-045412.step1.auth-only.json, TD-TC-045412.step2.completion.json<br>TC-045413 → TD-TC-045413.step1.auth-only.json, TD-TC-045413.step2.completion.json<br>TC-045415 → TD-TC-045415.step1.auth-only.json, TD-TC-045415.step2.cancellation.json, TD-TC-045415.step3.totals.json<br>TC-045416 → TD-TC-045416.step1.auth-only.json, TD-TC-045416.step2.completion.json, TD-TC-045416.step3.totals.json<br>TC-045417 → TD-TC-045417.step1.auth-only.json, TD-TC-045417.step2.totals.json<br>TC-045420 → TD-TC-045420.json<br>TC-045425 → TD-TC-045425.step1.auth-only.json, TD-TC-045425.step2.cancellation.json<br>TC-045426 → TD-TC-045426.step1.auth-only.json, TD-TC-045426.step2.completion.json<br>TC-045427 → TD-TC-045427.step1.auth-only.json, TD-TC-045427.step2.completion.json, TD-TC-045427.step3.reversal.json<br>TC-045428 → TD-TC-045428.step1.auth-only.json, TD-TC-045428.step2.completion.json<br>TC-045429 → TD-TC-045429.step1.auth-only.json, TD-TC-045429.step2.completion.json<br>TC-045431 → TD-TC-045431.step1.auth-only.json, TD-TC-045431.step2.cancellation.json, TD-TC-045431.step3.totals.json<br>TC-045432 → TD-TC-045432.step1.auth-only.json, TD-TC-045432.step2.completion.json, TD-TC-045432.step3.totals.json<br>TC-045433 → TD-TC-045433.step1.auth-only.json, TD-TC-045433.step2.totals.json<br>TC-045436 → TD-TC-045436.json<br>TC-045441 → TD-TC-045441.step1.auth-only.json, TD-TC-045441.step2.cancellation.json<br>TC-045442 → TD-TC-045442.step1.auth-only.json, TD-TC-045442.step2.completion.json<br>TC-045443 → TD-TC-045443.step1.auth-only.json, TD-TC-045443.step2.completion.json, TD-TC-045443.step3.reversal.json<br>TC-045444 → TD-TC-045444.step1.auth-only.json, TD-TC-045444.step2.completion.json<br>TC-045445 → TD-TC-045445.step1.auth-only.json, TD-TC-045445.step2.completion.json<br>TC-045447 → TD-TC-045447.step1.auth-only.json, TD-TC-045447.step2.cancellation.json, TD-TC-045447.step3.totals.json<br>TC-045448 → TD-TC-045448.step1.auth-only.json, TD-TC-045448.step2.completion.json, TD-TC-045448.step3.totals.json<br>TC-045449 → TD-TC-045449.step1.auth-only.json, TD-TC-045449.step2.totals.json<br>TC-045452 → TD-TC-045452.json<br>TC-045457 → TD-TC-045457.step1.auth-only.json, TD-TC-045457.step2.cancellation.json<br>TC-045458 → TD-TC-045458.step1.auth-only.json, TD-TC-045458.step2.completion.json<br>TC-045459 → TD-TC-045459.step1.auth-only.json, TD-TC-045459.step2.completion.json, TD-TC-045459.step3.reversal.json<br>TC-045460 → TD-TC-045460.step1.auth-only.json, TD-TC-045460.step2.completion.json<br>TC-045461 → TD-TC-045461.step1.auth-only.json, TD-TC-045461.step2.completion.json<br>TC-045463 → TD-TC-045463.step1.auth-only.json, TD-TC-045463.step2.cancellation.json, TD-TC-045463.step3.totals.json<br>TC-045464 → TD-TC-045464.step1.auth-only.json, TD-TC-045464.step2.completion.json, TD-TC-045464.step3.totals.json<br>TC-045465 → TD-TC-045465.step1.auth-only.json, TD-TC-045465.step2.totals.json<br>TC-045468 → TD-TC-045468.json<br>TC-045469 → TD-TC-045469.step1.balance-inquiry.json, TD-TC-045469.step2.totals.json<br>TC-045470 → TD-TC-045470.json<br>TC-045472 → TD-TC-045472.json<br>TC-045473 → TD-TC-045473.step1.balance-inquiry.json, TD-TC-045473.step2.totals.json<br>TC-045474 → TD-TC-045474.json<br>TC-045476 → TD-TC-045476.json<br>TC-045477 → TD-TC-045477.step1.balance-inquiry.json, TD-TC-045477.step2.totals.json<br>TC-045479 → TD-TC-045479.json<br>TC-045480 → TD-TC-045480.step1.balance-inquiry.json, TD-TC-045480.step2.totals.json<br>TC-045482 → TD-TC-045482.json<br>TC-045483 → TD-TC-045483.step1.balance-inquiry.json, TD-TC-045483.step2.totals.json<br>TC-045485 → TD-TC-045485.json<br>TC-045486 → TD-TC-045486.step1.balance-inquiry.json, TD-TC-045486.step2.totals.json<br>TC-045488 → TD-TC-045488.json<br>TC-045489 → TD-TC-045489.step1.balance-inquiry.json, TD-TC-045489.step2.totals.json<br>TC-045491 → TD-TC-045491.json<br>TC-045492 → TD-TC-045492.step1.balance-inquiry.json, TD-TC-045492.step2.totals.json<br>TC-045494 → TD-TC-045494.json<br>TC-045495 → TD-TC-045495.json<br>TC-045496 → TD-TC-045496.json<br>TC-045497 → TD-TC-045497.json<br>TC-045498 → TD-TC-045498.json<br>TC-045499 → TD-TC-045499.json<br>TC-045500 → TD-TC-045500.json<br>TC-045501 → TD-TC-045501.json<br>TC-045502 → TD-TC-045502.json<br>TC-045503 → TD-TC-045503.json<br>TC-045504 → TD-TC-045504.json<br>TC-045505 → TD-TC-045505.json<br>TC-045506 → TD-TC-045506.json<br>TC-045507 → TD-TC-045507.json<br>TC-045508 → TD-TC-045508.json<br>TC-045510 → TD-TC-045510.json<br>TC-045511 → TD-TC-045511.json<br>TC-045513 → TD-TC-045513.json<br>TC-045514 → TD-TC-045514.json<br>TC-045516 → TD-TC-045516.json<br>TC-045518 → TD-TC-045518.json<br>TC-045520 → TD-TC-045520.json<br>TC-045522 → TD-TC-045522.json<br>TC-045524 → TD-TC-045524.json<br>TC-045526 → TD-TC-045526.json<br>TC-045528 → TD-TC-045528.json<br>TC-045530 → TD-TC-045530.json<br>TC-045532 → TD-TC-045532.json<br>TC-045534 → TD-TC-045534.json<br>TC-045536 → TD-TC-045536.json<br>TC-045538 → TD-TC-045538.json<br>TC-045539 → TD-TC-045539.json<br>TC-045540 → TD-TC-045540.json<br>TC-045541 → TD-TC-045541.json<br>TC-045542 → TD-TC-045542.json<br>TC-045543 → TD-TC-045543.json<br>TC-045544 → TD-TC-045544.json

</td>
<td align="left" valign="top">

**Reported test data finding**<br>(Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)))<br>`D-11`

</td>
<td align="left" valign="top">

**Prompt Code is not valid (Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator)).**<br><br>**What the checker reports:** '0073' has Card Type '073', not 020 (Credit).<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-045125.<br><br>**Fix:** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.393** (printed 13-60), Element 78 Prompt Code (Chapter 13): "this is a 4-character Prompt Code that identifies the transaction's Transaction Type (one character) and Card Type (three characters)." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**ATL105 2026-3, PDF p.538** (printed Appendix G-1), Appendix G. Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=538>)<br>
**ATL105 2026-3, PDF p.514** (printed Appendix E-4), Appendix E. Valid Card Type Codes: "020 Credit Credit" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=514>)<br>
**ATL105 2026-3, PDF p.393** (printed 13-60): definition of Element 78 Prompt Code (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=393>)<br>
**Compendium p.69**: Element 78 Prompt Code, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=69>)<br><br>
**Detailed report:** [Main defect 6](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p6>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045126** (BR81_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045126.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073` ⚠️<br>• **Account Number** = **`5560991059457599`**<br>• **Card Discretionary Block Data** = **`28092013641621152710`**<br>• **Encrypted PIN Block Data** = **`7D1D33FB40E85AAA29206348D5CAA6E91757`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451261`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** '0073' has Card Type '073', not 020 (Credit). ⚠️<br>• **Actual** = `0073` ⚠️<br>• **Expected** = A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Corrected version.** A value that meets: Transaction Type '0' = POS Purchase/Capture; Card Type '073' = see Appendix E.<br><br>**Check by hand:** step 1, [TD-TC-045126.json line 10](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045126.json#L10>) → Standard Message Data Segment (Segment 100) → `PromptCode` - this is Element 78 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**32 TCs** (Main)<br>TC-045144 → TD-TC-045144.step1.purchase.json, TD-TC-045144.step2.totals.json<br>TC-045173 → TD-TC-045173.step1.purchase.json, TD-TC-045173.step2.totals.json<br>TC-045199 → TD-TC-045199.step1.purchase.json, TD-TC-045199.step2.totals.json<br>TC-045230 → TD-TC-045230.step1.purchase.json, TD-TC-045230.step2.totals.json<br>TC-045254 → TD-TC-045254.step1.purchase.json, TD-TC-045254.step2.totals.json<br>TC-045278 → TD-TC-045278.step1.purchase.json, TD-TC-045278.step2.totals.json<br>TC-045301 → TD-TC-045301.step1.purchase.json, TD-TC-045301.step2.totals.json<br>TC-045326 → TD-TC-045326.step1.purchase.json, TD-TC-045326.step2.totals.json<br>TC-045346 → TD-TC-045346.step1.auth-only.json, TD-TC-045346.step2.completion.json, TD-TC-045346.step3.totals.json<br>TC-045347 → TD-TC-045347.step1.auth-only.json, TD-TC-045347.step2.totals.json<br>TC-045365 → TD-TC-045365.step1.auth-only.json, TD-TC-045365.step2.completion.json, TD-TC-045365.step3.totals.json<br>TC-045366 → TD-TC-045366.step1.auth-only.json, TD-TC-045366.step2.totals.json<br>TC-045384 → TD-TC-045384.step1.auth-only.json, TD-TC-045384.step2.completion.json, TD-TC-045384.step3.totals.json<br>TC-045385 → TD-TC-045385.step1.auth-only.json, TD-TC-045385.step2.totals.json<br>TC-045400 → TD-TC-045400.step1.auth-only.json, TD-TC-045400.step2.completion.json, TD-TC-045400.step3.totals.json<br>TC-045401 → TD-TC-045401.step1.auth-only.json, TD-TC-045401.step2.totals.json<br>TC-045416 → TD-TC-045416.step1.auth-only.json, TD-TC-045416.step2.completion.json, TD-TC-045416.step3.totals.json<br>TC-045417 → TD-TC-045417.step1.auth-only.json, TD-TC-045417.step2.totals.json<br>TC-045432 → TD-TC-045432.step1.auth-only.json, TD-TC-045432.step2.completion.json, TD-TC-045432.step3.totals.json<br>TC-045433 → TD-TC-045433.step1.auth-only.json, TD-TC-045433.step2.totals.json<br>TC-045448 → TD-TC-045448.step1.auth-only.json, TD-TC-045448.step2.completion.json, TD-TC-045448.step3.totals.json<br>TC-045449 → TD-TC-045449.step1.auth-only.json, TD-TC-045449.step2.totals.json<br>TC-045464 → TD-TC-045464.step1.auth-only.json, TD-TC-045464.step2.completion.json, TD-TC-045464.step3.totals.json<br>TC-045465 → TD-TC-045465.step1.auth-only.json, TD-TC-045465.step2.totals.json<br>TC-045469 → TD-TC-045469.step1.balance-inquiry.json, TD-TC-045469.step2.totals.json<br>TC-045473 → TD-TC-045473.step1.balance-inquiry.json, TD-TC-045473.step2.totals.json<br>TC-045477 → TD-TC-045477.step1.balance-inquiry.json, TD-TC-045477.step2.totals.json<br>TC-045480 → TD-TC-045480.step1.balance-inquiry.json, TD-TC-045480.step2.totals.json<br>TC-045483 → TD-TC-045483.step1.balance-inquiry.json, TD-TC-045483.step2.totals.json<br>TC-045486 → TD-TC-045486.step1.balance-inquiry.json, TD-TC-045486.step2.totals.json<br>TC-045489 → TD-TC-045489.step1.balance-inquiry.json, TD-TC-045489.step2.totals.json<br>TC-045492 → TD-TC-045492.step1.balance-inquiry.json, TD-TC-045492.step2.totals.json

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
**Detailed report:** [Main defect 7](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p7>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045144** (BR81_TS1_TC23)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture approved → Totals Request<br>**File:** `TD-TC-045144.step1.purchase.json`, `TD-TC-045144.step2.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045144.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560985159320061`**<br>• **Card Discretionary Block Data** = **`32072018296661454810`**<br>• **Encrypted PIN Block Data** = **`7EE2EC657256E1F1CDE706C2074C51BA5495`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451441`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-045144.step2.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`101`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`7NHQTSPI`**<br>• **Software Version** = **`0BXSB7DZ`**<br>• **Firmware Version** = **`YVBFM4TJ`**<br>• **Sequence Number** = **`451442`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00001500`**<br>• **Card Label** = **`EF  `** ⚠️<br>• **Card Type Total Count** = **`00001`**<br>• **Card Type Total Amount** = **`00001500`**<br><br>**The question.** 'EF  ' is not the CC bucket of a MasterCard Credit card. ⚠️<br>• **Actual** = `EF  ` ⚠️<br>• **Expected** = A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Corrected version.** A value that meets: Fixed 4 characters, left-aligned and space-filled; CC = Credit bucket.<br><br>**Check by hand:** step 2, [TD-TC-045144.step2.totals.json line 20](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045144.step2.totals.json#L20>) → Totals Data Segment (Segment 105) → `CardLabel` - this is Element 13 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**28 TCs** (Main)<br>TC-045284 → TD-TC-045284.json<br>TC-045286 → TD-TC-045286.json<br>TC-045287 → TD-TC-045287.json<br>TC-045288 → TD-TC-045288.json<br>TC-045289 → TD-TC-045289.json<br>TC-045291 → TD-TC-045291.json<br>TC-045292 → TD-TC-045292.json<br>TC-045293 → TD-TC-045293.json<br>TC-045294 → TD-TC-045294.json<br>TC-045297 → TD-TC-045297.json<br>TC-045298 → TD-TC-045298.json<br>TC-045299 → TD-TC-045299.step1.purchase.json, TD-TC-045299.step2.reversal.json<br>TC-045300 → TD-TC-045300.step1.purchase.json, TD-TC-045300.step2.reversal.json, TD-TC-045300.step3.totals.json<br>TC-045301 → TD-TC-045301.step1.purchase.json, TD-TC-045301.step2.totals.json<br>TC-045302 → TD-TC-045302.json<br>TC-045303 → TD-TC-045303.json<br>TC-045307 → TD-TC-045307.json<br>TC-045436 → TD-TC-045436.json<br>TC-045441 → TD-TC-045441.step1.auth-only.json, TD-TC-045441.step2.cancellation.json<br>TC-045442 → TD-TC-045442.step1.auth-only.json, TD-TC-045442.step2.completion.json<br>TC-045443 → TD-TC-045443.step1.auth-only.json, TD-TC-045443.step2.completion.json, TD-TC-045443.step3.reversal.json<br>TC-045444 → TD-TC-045444.step1.auth-only.json, TD-TC-045444.step2.completion.json<br>TC-045445 → TD-TC-045445.step1.auth-only.json, TD-TC-045445.step2.completion.json<br>TC-045447 → TD-TC-045447.step1.auth-only.json, TD-TC-045447.step2.cancellation.json, TD-TC-045447.step3.totals.json<br>TC-045448 → TD-TC-045448.step1.auth-only.json, TD-TC-045448.step2.completion.json, TD-TC-045448.step3.totals.json<br>TC-045449 → TD-TC-045449.step1.auth-only.json, TD-TC-045449.step2.totals.json<br>TC-045488 → TD-TC-045488.json<br>TC-045489 → TD-TC-045489.step1.balance-inquiry.json, TD-TC-045489.step2.totals.json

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
**Detailed report:** [Main defect 8](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p8>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: Message type.** `Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `108`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5564812366545296`**<br>• **Card Discretionary Block Data** = **`0932`**<br>• **Encrypted PIN Block Data** = **`C31A21595B3709681B774FD087811F76E395`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`452841`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `064`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`101`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100100004`**<br>• Table `032` **POS Additional Information Indicator**: Length = **`006`**, Data = **`08001C`**<br>• Table `049` **Merchant Supplementary Data**: Length = **`004`**, Data = **`021C`**<br><br>**The question.** Table 005 entry mode 10 marks a transaction with stored credentials. ATL105 requires the merchant to send the Initial/Credential on File indicator for all COF transactions, the Transaction Initiation Indicator for all subsequent COF transactions and, for MasterCard, the MIT/CIT category. Missing: Table 056 sub-table 09 (MasterCard MIT/CIT category). ⚠️<br>• **Actual** = `tables sent: 005, 031, 030, 032, 049` ⚠️<br>• **Expected** = Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Corrected version.** Add Table 056 sub-table 09 (MasterCard MIT/CIT category).<br><br>**Check by hand:** step 1, [TD-TC-045284.json line 27](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045284.json#L27>) → Variable Information Data Segment (Segment 111)

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045547 → TD-TC-045547.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Negative tests whose premise is not in ATL105 - the expected decline is not justified)<br>`C-02`

</td>
<td align="left" valign="top">

**Negative tests whose premise is not in ATL105 - the expected decline is not justified.**<br><br>**What the checker reports:** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was rejected on TC-045209.<br><br>**Fix:** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.165** (printed 11-5), Section 11.1 Financial Transactions (Data Section No. 3): "All Financial Transaction Requests contain none, one, or more of the following data segments in Field Nos. 4–9." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=165>)<br><br>
**Detailed report:** [Main defect 5](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p5>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045547** (BR81_TS1_TC2)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EBT Data Segment omitted where requires it → declined"*<br>**Goal:** EBT Data Segment (segment 103) omitted where p.407 requires it<br>**File:** `TD-TC-045547.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5562606391977967`**<br>• **Card Discretionary Block Data** = **`32112011787315748610`**<br>• **Encrypted PIN Block Data** = **`87427AEAB47B8875B119BCB55A618944A421`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455471`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** PDF p.407 (printed 13-67) mentions the segment but does not make it required. The test case's own citation for p.407 (spec_basis, ATL105) reads "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" - it says nothing about EBT Data Segment. Section 11.1 lists Segment 103 as conditional (C): it is sent only when the transaction needs its data, and nothing in this MasterCard Credit test needs it - so leaving it out is correct and BUYPASS has no reason to decline. ⚠️<br>• **Actual** = `test_objective` = `EBT Data Segment (segment 103) omitted where p.407 requires it`; expected Response Code `1`; `spec_basis[0]` = p.407: "001-61 Fleet Data Segment (No. 101) 001-381 Product Code Data Segment (No. 102) 001-3334 EBT Data Segment (No. 103)" ⚠️<br>• **Expected** = Remove the test or rewrite it around a rule ATL105 states.<br><br>**Corrected version.** Remove the test or rewrite it around a rule ATL105 states.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 363](<../../../../30_11_11_full_run/kentucky_ebt/test_cases/test_cases.jsonl#L363>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045138 → TD-TC-045138.step1.purchase.json, TD-TC-045138.step2.reversal.json

</td>
<td align="left" valign="top">

**Test design / labelling defect**<br>('Different terminal' negative tests use a terminal BUYPASS does not know)<br>`C-07`

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ❌ confirmed for this example (medium confidence).<br><br>**Fix:** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.410** (printed 13-77), Element 102 Terminal Identifier (Chapter 13): "The Terminal Identifier must be assigned by and set up at BUYPASS." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**ATL105 2026-3, PDF p.38** (printed 2-5), Section 2.3.1 Time-out by Customer's Host/Controller/POS System: "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=38>)<br>
**ATL105 2026-3, PDF p.410** (printed 13-77): definition of Element 102 Terminal Identifier (format, length and values) - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=410>)<br>
**Compendium p.75**: Element 102 Terminal Identifier, the field in the compendium - [open compendium](<../../regression-artifact-validator/ATL105_Reference_Compendium.pdf#page=75>)<br><br>
**Detailed report:** [Main defect 9](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p9>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045138** (BR81_TS1_TC17)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-045138.step1.purchase.json`, `TD-TC-045138.step2.reversal.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045138.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560969905179914`**<br>• **Card Discretionary Block Data** = **`31112016232217778210`**<br>• **Encrypted PIN Block Data** = **`972C15CA9330769D1EC6E5A7FA1DFDF5C55A`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451381`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-045138.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821002`** ❌<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560969905179914`**<br>• **Card Discretionary Block Data** = **`3111`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451381`**<br>• **Approval Number** = **`3I6G9B`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**What is wrong.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ❌<br>• **Actual** = `JX41894821002` ❌<br>• **Expected** = Use a second real terminal of the same merchant.<br><br>**Corrected version.** a second real Terminal Identifier of the same merchant assigned by BUYPASS<br><br>**Check by hand:** step 2, [TD-TC-045138.step2.reversal.json line 9](<../../../../30_11_11_full_run/kentucky_ebt/test_data/TD-TC-045138.step2.reversal.json#L9>) → Standard Message Data Segment (Segment 100) → `TerminalIdentifier` - this is Element 102 of ATL105

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**77 TCs** (Main)<br>TC-045143 → TD-TC-045143.step1.purchase.json, TD-TC-045143.step2.reversal.json, TD-TC-045143.step3.totals.json<br>TC-045171 → TD-TC-045171.step1.purchase.json, TD-TC-045171.step2.reversal.json<br>TC-045172 → TD-TC-045172.step1.purchase.json, TD-TC-045172.step2.reversal.json, TD-TC-045172.step3.totals.json<br>TC-045180 → TD-TC-045180.step1.purchase.json, TD-TC-045180.step2.reversal.json<br>TC-045197 → TD-TC-045197.step1.purchase.json, TD-TC-045197.step2.reversal.json<br>TC-045198 → TD-TC-045198.step1.purchase.json, TD-TC-045198.step2.reversal.json, TD-TC-045198.step3.totals.json<br>TC-045207 → TD-TC-045207.json<br>TC-045210 → TD-TC-045210.json<br>TC-045211 → TD-TC-045211.json<br>TC-045228 → TD-TC-045228.step1.purchase.json, TD-TC-045228.step2.reversal.json<br>TC-045229 → TD-TC-045229.step1.purchase.json, TD-TC-045229.step2.reversal.json, TD-TC-045229.step3.totals.json<br>TC-045252 → TD-TC-045252.step1.purchase.json, TD-TC-045252.step2.reversal.json<br>TC-045253 → TD-TC-045253.step1.purchase.json, TD-TC-045253.step2.reversal.json, TD-TC-045253.step3.totals.json<br>TC-045276 → TD-TC-045276.step1.purchase.json, TD-TC-045276.step2.reversal.json<br>TC-045277 → TD-TC-045277.step1.purchase.json, TD-TC-045277.step2.reversal.json, TD-TC-045277.step3.totals.json<br>TC-045299 → TD-TC-045299.step1.purchase.json, TD-TC-045299.step2.reversal.json<br>TC-045300 → TD-TC-045300.step1.purchase.json, TD-TC-045300.step2.reversal.json, TD-TC-045300.step3.totals.json<br>TC-045324 → TD-TC-045324.step1.purchase.json, TD-TC-045324.step2.reversal.json<br>TC-045325 → TD-TC-045325.step1.purchase.json, TD-TC-045325.step2.reversal.json, TD-TC-045325.step3.totals.json<br>TC-045337 → TD-TC-045337.step1.auth-only.json, TD-TC-045337.step2.cancellation.json<br>TC-045339 → TD-TC-045339.step1.auth-only.json, TD-TC-045339.step2.completion.json, TD-TC-045339.step3.reversal.json<br>TC-045344 → TD-TC-045344.step1.auth-only.json, TD-TC-045344.step2.cancellation.json, TD-TC-045344.step3.cancellation.json<br>TC-045345 → TD-TC-045345.step1.auth-only.json, TD-TC-045345.step2.cancellation.json, TD-TC-045345.step3.totals.json<br>TC-045356 → TD-TC-045356.step1.auth-only.json, TD-TC-045356.step2.cancellation.json<br>TC-045358 → TD-TC-045358.step1.auth-only.json, TD-TC-045358.step2.completion.json, TD-TC-045358.step3.reversal.json<br>TC-045363 → TD-TC-045363.step1.auth-only.json, TD-TC-045363.step2.cancellation.json, TD-TC-045363.step3.cancellation.json<br>TC-045364 → TD-TC-045364.step1.auth-only.json, TD-TC-045364.step2.cancellation.json, TD-TC-045364.step3.totals.json<br>TC-045370 → TD-TC-045370.step1.auth-only.json, TD-TC-045370.step2.cancellation.json<br>TC-045377 → TD-TC-045377.step1.auth-only.json, TD-TC-045377.step2.cancellation.json<br>TC-045379 → TD-TC-045379.step1.auth-only.json, TD-TC-045379.step2.completion.json, TD-TC-045379.step3.reversal.json<br>TC-045382 → TD-TC-045382.step1.auth-only.json, TD-TC-045382.step2.cancellation.json, TD-TC-045382.step3.cancellation.json<br>TC-045383 → TD-TC-045383.step1.auth-only.json, TD-TC-045383.step2.cancellation.json, TD-TC-045383.step3.totals.json<br>TC-045393 → TD-TC-045393.step1.auth-only.json, TD-TC-045393.step2.cancellation.json<br>TC-045395 → TD-TC-045395.step1.auth-only.json, TD-TC-045395.step2.completion.json, TD-TC-045395.step3.reversal.json<br>TC-045398 → TD-TC-045398.step1.auth-only.json, TD-TC-045398.step2.cancellation.json, TD-TC-045398.step3.cancellation.json<br>TC-045399 → TD-TC-045399.step1.auth-only.json, TD-TC-045399.step2.cancellation.json, TD-TC-045399.step3.totals.json<br>TC-045409 → TD-TC-045409.step1.auth-only.json, TD-TC-045409.step2.cancellation.json<br>TC-045411 → TD-TC-045411.step1.auth-only.json, TD-TC-045411.step2.completion.json, TD-TC-045411.step3.reversal.json<br>TC-045414 → TD-TC-045414.step1.auth-only.json, TD-TC-045414.step2.cancellation.json, TD-TC-045414.step3.cancellation.json<br>TC-045415 → TD-TC-045415.step1.auth-only.json, TD-TC-045415.step2.cancellation.json, TD-TC-045415.step3.totals.json<br>TC-045425 → TD-TC-045425.step1.auth-only.json, TD-TC-045425.step2.cancellation.json<br>TC-045427 → TD-TC-045427.step1.auth-only.json, TD-TC-045427.step2.completion.json, TD-TC-045427.step3.reversal.json<br>TC-045430 → TD-TC-045430.step1.auth-only.json, TD-TC-045430.step2.cancellation.json, TD-TC-045430.step3.cancellation.json<br>TC-045431 → TD-TC-045431.step1.auth-only.json, TD-TC-045431.step2.cancellation.json, TD-TC-045431.step3.totals.json<br>TC-045441 → TD-TC-045441.step1.auth-only.json, TD-TC-045441.step2.cancellation.json<br>TC-045443 → TD-TC-045443.step1.auth-only.json, TD-TC-045443.step2.completion.json, TD-TC-045443.step3.reversal.json<br>TC-045446 → TD-TC-045446.step1.auth-only.json, TD-TC-045446.step2.cancellation.json, TD-TC-045446.step3.cancellation.json<br>TC-045447 → TD-TC-045447.step1.auth-only.json, TD-TC-045447.step2.cancellation.json, TD-TC-045447.step3.totals.json<br>TC-045457 → TD-TC-045457.step1.auth-only.json, TD-TC-045457.step2.cancellation.json<br>TC-045459 → TD-TC-045459.step1.auth-only.json, TD-TC-045459.step2.completion.json, TD-TC-045459.step3.reversal.json<br>TC-045462 → TD-TC-045462.step1.auth-only.json, TD-TC-045462.step2.cancellation.json, TD-TC-045462.step3.cancellation.json<br>TC-045463 → TD-TC-045463.step1.auth-only.json, TD-TC-045463.step2.cancellation.json, TD-TC-045463.step3.totals.json<br>TC-045468 → TD-TC-045468.json<br>TC-045469 → TD-TC-045469.step1.balance-inquiry.json, TD-TC-045469.step2.totals.json<br>TC-045470 → TD-TC-045470.json<br>TC-045472 → TD-TC-045472.json<br>TC-045473 → TD-TC-045473.step1.balance-inquiry.json, TD-TC-045473.step2.totals.json<br>TC-045474 → TD-TC-045474.json<br>TC-045476 → TD-TC-045476.json<br>TC-045477 → TD-TC-045477.step1.balance-inquiry.json, TD-TC-045477.step2.totals.json<br>TC-045479 → TD-TC-045479.json<br>TC-045480 → TD-TC-045480.step1.balance-inquiry.json, TD-TC-045480.step2.totals.json<br>TC-045482 → TD-TC-045482.json<br>TC-045483 → TD-TC-045483.step1.balance-inquiry.json, TD-TC-045483.step2.totals.json<br>TC-045485 → TD-TC-045485.json<br>TC-045486 → TD-TC-045486.step1.balance-inquiry.json, TD-TC-045486.step2.totals.json<br>TC-045488 → TD-TC-045488.json<br>TC-045489 → TD-TC-045489.step1.balance-inquiry.json, TD-TC-045489.step2.totals.json<br>TC-045491 → TD-TC-045491.json<br>TC-045492 → TD-TC-045492.step1.balance-inquiry.json, TD-TC-045492.step2.totals.json<br>TC-045509 → TD-TC-045509.step1.purchase.json, TD-TC-045509.step2.reversal.json, TD-TC-045509.step3.reversal.json<br>TC-045512 → TD-TC-045512.step1.purchase.json, TD-TC-045512.step2.reversal.json, TD-TC-045512.step3.reversal.json<br>TC-045515 → TD-TC-045515.step1.purchase.json, TD-TC-045515.step2.reversal.json, TD-TC-045515.step3.reversal.json<br>TC-045517 → TD-TC-045517.step1.purchase.json, TD-TC-045517.step2.reversal.json, TD-TC-045517.step3.reversal.json<br>TC-045519 → TD-TC-045519.step1.purchase.json, TD-TC-045519.step2.reversal.json, TD-TC-045519.step3.reversal.json<br>TC-045521 → TD-TC-045521.step1.purchase.json, TD-TC-045521.step2.reversal.json, TD-TC-045521.step3.reversal.json<br>TC-045523 → TD-TC-045523.step1.purchase.json, TD-TC-045523.step2.reversal.json, TD-TC-045523.step3.reversal.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(Expected Response Code not stated for a step, or several codes accepted)<br>`C-04`

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>**What the checker reports:** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs. The same finding was sent to BUYPASS / SME on TC-045142.<br><br>**Fix:** State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "0 Approved—Purchase/Capture" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br>
**ATL105 2026-3, PDF p.397** (printed 13-64), Element 83 Response Code (Chapter 13): "2 Approved—Authorization only" - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=397>)<br><br>
**Detailed report:** [Main defect 10](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p10>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045143** (BR81_TS1_TC22)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Purchase/Capture → Purchase Reversal → Totals Request<br>**File:** `TD-TC-045143.step1.purchase.json`, `TD-TC-045143.step2.reversal.json`, `TD-TC-045143.step3.totals.json`, status `pending_sme`<br><br>**Step 1 file: `TD-TC-045143.step1.purchase.json`**<br>`EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`124`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560992698805032`**<br>• **Card Discretionary Block Data** = **`28092016675122060610`**<br>• **Encrypted PIN Block Data** = **`A7C52E72945B986B273E749FDF9CC1E67F71`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451431`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`042`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br>• **EMV Request Data Segment (Segment 130)**, Length **`0204`**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**Step 2 file: `TD-TC-045143.step2.reversal.json`**<br>`Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br>• **Standard Message Data Segment (Segment 100)**, Length **`078`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `8` + `073`<br>• **Account Number** = **`5560992698805032`**<br>• **Card Discretionary Block Data** = **`2809`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451431`**<br>• **Approval Number** = **`T537BM`**<br>• **Partial Approval Indicator** = **`1`**<br>• **Variable Information Data Segment (Segment 111)**, Length **`026`**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br><br>**Step 3 file: `TD-TC-045143.step3.totals.json`**<br>`Totals Request`, version **`ATL105`**, **Number of Segments** = **`01`** (Segments 105). ✅ (declared count matches the blocks present)<br>• **Totals Data Segment (Segment 105)**, Length **`084`**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = **`990`**<br>• **Totals Date** = **`111111`**<br>• **Hardware Version** = **`APGROD87`**<br>• **Software Version** = **`DGBS6D9A`**<br>• **Firmware Version** = **`1YTB8144`**<br>• **Sequence Number** = **`451432`**<br>• **Currency Code** = **`840`**<br>• **Grand Total** = **`00000000`**<br><br>**The question.** The expected response is left open ('?'), so a run cannot pass or fail on the Response Code. Element 83 has a separate approval code for each kind of transaction. ⚠️<br>• **Actual** = `step 2 expected_response` = `null` ⚠️<br>• **Expected** = State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Corrected version.** State the expected Response Code for this transaction type (from BUYPASS or a reference run).<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 19](<../../../../30_11_11_full_run/kentucky_ebt/test_cases/test_cases.jsonl#L19>)) → `step 2 expected_response`

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**35 TCs** (Main)<br>TC-045126 → TD-TC-045126.json<br>TC-045132 → TD-TC-045132.json<br>TC-045133 → TD-TC-045133.json<br>TC-045139 → TD-TC-045139.json<br>TC-045154 → TD-TC-045154.json<br>TC-045160 → TD-TC-045160.json<br>TC-045161 → TD-TC-045161.json<br>TC-045167 → TD-TC-045167.json<br>TC-045181 → TD-TC-045181.json<br>TC-045188 → TD-TC-045188.json<br>TC-045194 → TD-TC-045194.json<br>TC-045212 → TD-TC-045212.json<br>TC-045219 → TD-TC-045219.json<br>TC-045225 → TD-TC-045225.json<br>TC-045236 → TD-TC-045236.json<br>TC-045243 → TD-TC-045243.json<br>TC-045249 → TD-TC-045249.json<br>TC-045260 → TD-TC-045260.json<br>TC-045267 → TD-TC-045267.json<br>TC-045273 → TD-TC-045273.json<br>TC-045284 → TD-TC-045284.json<br>TC-045291 → TD-TC-045291.json<br>TC-045297 → TD-TC-045297.json<br>TC-045308 → TD-TC-045308.json<br>TC-045315 → TD-TC-045315.json<br>TC-045321 → TD-TC-045321.json<br>TC-045545 → TD-TC-045545.json<br>TC-045546 → TD-TC-045546.json<br>TC-045548 → TD-TC-045548.json<br>TC-045549 → TD-TC-045549.json<br>TC-045550 → TD-TC-045550.json<br>TC-045551 → TD-TC-045551.json<br>TC-045553 → TD-TC-045553.json<br>TC-045554 → TD-TC-045554.json<br>TC-045556 → TD-TC-045556.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-03`

</td>
<td align="left" valign="top">

**The quote cited for p.153 is not word-for-word in ATL105 (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Quote the text exactly as it appears on the page.<br><br>**Specification check:**<br>
No ATL105 sentence is attached to this finding - read the reason above.<br><br>
**Detailed report:** [Main defect 11](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p11>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045126** (BR81_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved"*<br>**Goal:** Happy path: Purchase/Capture sending Table 005 Point-of-Service Entry Mode Information<br>**File:** `TD-TC-045126.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`03`** (Segments 100, 111, 130). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5560991059457599`**<br>• **Card Discretionary Block Data** = **`28092013641621152710`**<br>• **Encrypted PIN Block Data** = **`7D1D33FB40E85AAA29206348D5CAA6E91757`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`451261`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**Step 4: EMV Request Data Segment (Segment 130), Length `0204`.**<br>• **EMV chip data**: present ✅ (presence checked; cryptogram validity is not certified)<br>• **CA Public Key File Checksum** = **`2012091700000100000102171`**<br>• **EMV Card Sequence Number** = **`001`**<br>• **EMV Chip Data Length** = **`147`**<br>• **EMV Additional Information Indicator** = **`001`**<br>• **EMV Additional Information Length** = **`006`**<br>• **EMV Additional Information** = **`EMVYES`**<br><br>**The question.** The test case quotes "stored credential POS Entry Mode value of '10'" for p.153. Not word-for-word: all its words are on the cited page, but not in this form. ⚠️<br>• **Actual** = `spec_basis[1]` = `p.153: "stored credential POS Entry Mode value of '10'"` ⚠️<br>• **Expected** = Quote the text exactly as it appears on the page.<br><br>**Corrected version.** Quote the text exactly as it appears on the page.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 2](<../../../../30_11_11_full_run/kentucky_ebt/test_cases/test_cases.jsonl#L2>)) → `spec_basis[1]`

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**1 TC** (Main)<br>TC-045558 → TD-TC-045558.json

</td>
<td align="left" valign="top">

**Reported test design / labelling finding**<br>(The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context))<br>`Q-04`

</td>
<td align="left" valign="top">

**The rule exists, but the cited page does not state it (ATL105 citations in the test cases are on the wrong page, not ATL105 text, or about another context).**<br><br>**What the checker reports:** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so.<br><br>**Review:** ⚠️ validator-reported; not AI-confirmed for all listed TCs.<br><br>**Fix:** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Specification check:**<br>
**ATL105 2026-3, PDF p.203** (printed 11-43), Section 11.8.1 EMV Financial Transaction Request: "This segment is the only segment required for all EMV financial transactions." - [open PDF](<../../regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-3.pdf#page=203>)<br><br>
**Detailed report:** [Main defect 12](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Sheet_Easy_Read.md#p12>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045558** (BR81_TS1_TC3)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** EMV Request Data Segment (segment 130) omitted where p.77 requires it<br>**File:** `TD-TC-045558.json`, status `pending_sme`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version **`ATL105`**, **Number of Segments** = **`02`** (Segments 100, 111). ✅ (declared count matches the blocks present)<br><br>**Step 2: Standard Message Data Segment (Segment 100), Length `124`.**<br>• **Information Byte** = **`0`**<br>• **Terminal Identifier** = **`JX41894821001`**<br>• **Prompt Code** = `0` + `073`<br>• **Account Number** = **`5569457447932454`**<br>• **Card Discretionary Block Data** = **`28112015633854451810`**<br>• **Encrypted PIN Block Data** = **`27E32E477CFC64ECFE8BF89D241B802761AC`**<br>• **Nonfuel Amount** = **`1500`**<br>• **Sequence Number** = **`455581`**<br>• **Partial Approval Indicator** = **`1`**<br><br>**Step 3: Variable Information Data Segment (Segment 111), Length `042`.**<br>• Table `005` **Point-of-Service Entry Mode**: Length = **`003`**, Data = **`051`**<br>• Table `031` **POS Terminal Capability Code**: Length = **`002`**, Data = **`12`**<br>• Table `030` **POS Condition Code**: Length = **`010`**, Data = **`0100000004`**<br><br>**The question.** Segment 130 is required for all EMV financial transactions and step 1 is a chip read (Table 005 entry mode 05), so the negative test is valid - but PDF p.77 (printed 9-13) does not say so. ⚠️<br>• **Actual** = `test_objective` = `EMV Request Data Segment (segment 130) omitted where p.77 requires it` ⚠️<br>• **Expected** = Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Corrected version.** Cite Section 11.8 (Segment 130 required for all EMV financial transactions) as the basis.<br><br>**Check by hand:** the test case record ([test_cases.jsonl line 372](<../../../../30_11_11_full_run/kentucky_ebt/test_cases/test_cases.jsonl#L372>)) → `test_objective`

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 034.**<br><br>Worklist main A4 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `0b1984e0`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-046<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 034`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/18); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A4 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-046 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 038.**<br><br>Worklist main A5 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `b07a7a95`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-051<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 038`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/22); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A5 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-051 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 039.**<br><br>Worklist main A6 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `38f5f032`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-058<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 039`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/26); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A6 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-058 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 044.**<br><br>Worklist main A7 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `714a87b9`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-060<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 044`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/25); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A7 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-060 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 045.**<br><br>Worklist main A8 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `995dca22`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-061<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 045`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/27); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A8 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-061 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 046.**<br><br>Worklist main A9 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `a8ce07d5`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-062<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 046`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/28); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A9 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-062 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Rule check of Response Additional Information → Table 047.**<br><br>Worklist main A10 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify.<br><br>**Action:** rule governs what BUYPASS returns in the response<br><br>**Recorded review:** `74a7ebf1`; **NEEDS_SME**; confidence `low`; rules read: ADDINFO-RULE-063<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Response Additional Information → Table 047`<br><br>**Step 2: What the test data sends / setup.** `request Table 049 = 021C (sub-table 02 only, no I-049/30); no response data in the run` ⚠️<br><br>**Step 3: Conclusion.** Worklist main A10 (30-11): opened TD files of TC-045284/045286/045287; ADDINFO-RULE-063 is about data returned in the response (K-table), which request test data cannot certify. ⚠️<br><br>**Step 4: Action.** rule governs what BUYPASS returns in the response

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**Main**<br>`TC-045142`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expected Response Code not stated for a step, or several codes accepted.**<br><br>Worklist main C7 (30-11): opened the test case and both TD files; several codes accepted without a stated host setup - precedent G-14 NEEDS_SME.<br><br>**Action:** one stated Response Code<br><br>**Recorded review:** `4b7187d4`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045142** (BR81_TS1_TC21)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved"*<br>**Goal:** Valid flow: Purchase/Capture → Purchase Reversal<br>**File:** `TD-TC-045142.step1.purchase.json`, `TD-TC-045142.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `expected_response.response_code`<br><br>**Step 2: What the test data sends / setup.** `any of 0, 2 (value null) for Purchase/Capture → Purchase Reversal` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C7 (30-11): opened the test case and both TD files; several codes accepted without a stated host setup - precedent G-14 NEEDS_SME. ⚠️<br><br>**Step 4: Action.** one stated Response Code

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Main**<br>`TC-045284`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Expiry format for stored credentials (entry mode 10) not stated.**<br><br>Worklist main C8 (30-11): opened TD-TC-045284.json (T005=101); the spec does not decide the expiry format for entry mode 10.<br><br>**Action:** MMYY or YYMM - not stated for stored credentials<br><br>**Recorded review:** `71d953e1`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045284** (BR81_TS7_TC1)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Credential on File Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045284.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Card Discretionary Block Data (entry mode 10)`<br><br>**Step 2: What the test data sends / setup.** `0932` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C8 (30-11): opened TD-TC-045284.json (T005=101); the spec does not decide the expiry format for entry mode 10. ⚠️<br><br>**Step 4: Action.** MMYY or YYMM - not stated for stored credentials

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**Main**<br>`TC-045346`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Other points to confirm.**<br><br>Worklist main C9 (30-11): opened the step files of TC-045346; ATL105 does not decide EMV data on completions.<br><br>**Action:** not stated (only reversals are exempt from EMV data)<br><br>**Recorded review:** `3bd2db3c`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045346** (BR81_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-045346.step1.auth-only.json`, `TD-TC-045346.step2.completion.json`, `TD-TC-045346.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 2 completion → Segment 130`<br><br>**Step 2: What the test data sends / setup.** `Segment 130 absent on the completion of an EMV Authorization Only` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C9 (30-11): opened the step files of TC-045346; ATL105 does not decide EMV data on completions. ⚠️<br><br>**Step 4: Action.** not stated (only reversals are exempt from EMV data)

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**Main**<br>`TC-045346`

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**Totals: Authorization Only (AO) bucket after the flow.**<br><br>Worklist main C10 (30-11): opened the totals file; CODE-RULE-053 covers cancellations only, not completed authorizations.<br><br>**Action:** not stated whether the AO bucket is sent after completion<br><br>**Recorded review:** `10880543`; **NEEDS_SME**; confidence `low`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045346** (BR81_TS9_TC17)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved"*<br>**Goal:** Running total / state: Authorization Only → Purchase/Capture → Totals Request<br>**File:** `TD-TC-045346.step1.auth-only.json`, `TD-TC-045346.step2.completion.json`, `TD-TC-045346.step3.totals.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `step 3 Totals Request → Segment 105 buckets`<br><br>**Step 2: What the test data sends / setup.** `only bucket 'EF  ' after Authorization Only + completion` ⚠️<br><br>**Step 3: Conclusion.** Worklist main C10 (30-11): opened the totals file; CODE-RULE-053 covers cancellations only, not completed authorizations. ⚠️<br><br>**Step 4: Action.** not stated whether the AO bucket is sent after completion

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**24 TCs** (Main)<br>TC-045166 → TD-TC-045166.step1.purchase.json, TD-TC-045166.step2.reversal.json<br>TC-045193 → TD-TC-045193.step1.purchase.json, TD-TC-045193.step2.reversal.json<br>TC-045224 → TD-TC-045224.step1.purchase.json, TD-TC-045224.step2.reversal.json<br>TC-045248 → TD-TC-045248.step1.purchase.json, TD-TC-045248.step2.reversal.json<br>TC-045272 → TD-TC-045272.step1.purchase.json, TD-TC-045272.step2.reversal.json<br>TC-045296 → TD-TC-045296.step1.purchase.json, TD-TC-045296.step2.reversal.json<br>TC-045320 → TD-TC-045320.step1.purchase.json, TD-TC-045320.step2.reversal.json<br>TC-045334 → TD-TC-045334.step1.auth-only.json, TD-TC-045334.step2.cancellation.json<br>TC-045336 → TD-TC-045336.step1.auth-only.json, TD-TC-045336.step2.completion.json<br>TC-045353 → TD-TC-045353.step1.auth-only.json, TD-TC-045353.step2.cancellation.json<br>TC-045355 → TD-TC-045355.step1.auth-only.json, TD-TC-045355.step2.completion.json<br>TC-045374 → TD-TC-045374.step1.auth-only.json, TD-TC-045374.step2.cancellation.json<br>TC-045376 → TD-TC-045376.step1.auth-only.json, TD-TC-045376.step2.completion.json<br>TC-045390 → TD-TC-045390.step1.auth-only.json, TD-TC-045390.step2.cancellation.json<br>TC-045392 → TD-TC-045392.step1.auth-only.json, TD-TC-045392.step2.completion.json<br>TC-045406 → TD-TC-045406.step1.auth-only.json, TD-TC-045406.step2.cancellation.json<br>TC-045408 → TD-TC-045408.step1.auth-only.json, TD-TC-045408.step2.completion.json<br>TC-045422 → TD-TC-045422.step1.auth-only.json, TD-TC-045422.step2.cancellation.json<br>TC-045424 → TD-TC-045424.step1.auth-only.json, TD-TC-045424.step2.completion.json<br>TC-045438 → TD-TC-045438.step1.auth-only.json, TD-TC-045438.step2.cancellation.json<br>TC-045440 → TD-TC-045440.step1.auth-only.json, TD-TC-045440.step2.completion.json<br>TC-045454 → TD-TC-045454.step1.auth-only.json, TD-TC-045454.step2.cancellation.json<br>TC-045456 → TD-TC-045456.step1.auth-only.json, TD-TC-045456.step2.completion.json<br>TC-045557 → TD-TC-045557.json

</td>
<td align="left" valign="top">

**Open item: needs SME / client confirmation**<br>(not a confirmed defect)

</td>
<td align="left" valign="top">

**'Different terminal' negative tests use a terminal BUYPASS does not know.**<br><br>Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule.<br><br>**Review:** ⚠️ validator-reported point to confirm with BUYPASS / SME; not AI-reviewed.<br><br>**Action:** Use a second real terminal of the same merchant.<br><br>**Evidence:** [Technical report](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#defects-in-this-sheet>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045166** (BR81_TS2_TC16)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Terminal Identifier not matching the original → declined<br>**File:** `TD-TC-045166.step1.purchase.json`, `TD-TC-045166.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `TD-TC-045166.step2.reversal.json → Standard Message Data Segment → TerminalIdentifier`<br><br>**Step 2: What the test data sends / setup.** `JX41894821002` ⚠️<br><br>**Step 3: Conclusion.** Step 2 uses the generated Terminal Identifier 'JX41894821002' (method deliberate_violation_missing_carry). A Terminal Identifier must be assigned by and set up at BUYPASS, so a decline would only prove that an unknown terminal is rejected, not the same-device rule. ⚠️<br><br>**Step 4: Action.** Use a second real terminal of the same merchant.

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**Main**<br>`TC-045137`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**A negative test breaks more than the one rule it is meant to break.**<br><br>Worklist main C2 (30-11): opened TD-TC-045137 steps and Appendix E (financial prompt codes list '073 EBT food stamps EBT'); for a Kentucky EBT BR 073 is valid, the Credit expectation is a brand mix-up.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `2bfb3ec9`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045137** (BR81_TS1_TC16)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm)"*<br>**Goal:** Single rule broken: Purchase/Capture → Purchase Reversal with Sequence Number not matching the original → declined<br>**File:** `TD-TC-045137.step1.purchase.json`, `TD-TC-045137.step2.reversal.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073 / 8073 (Card Type 073)` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C2 (30-11): opened TD-TC-045137 steps and Appendix E (financial prompt codes list '073 EBT food stamps EBT'); for a Kentucky EBT BR 073 is valid, the Credit expectation is a brand mix-up.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Main**<br>`TC-045209`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Negative test premise contradicts ATL105 (the rule it claims to break does not exist).**<br><br>Worklist main C4 (30-11): opened TD-TC-045209.json and ATL105 10.5.3 (EBT supported transaction types: food stamp / cash benefit purchase, reversal (void), return, balance inquiry, voucher, TOR, void of return - no Mail/Phone Reversal); the premise is in ATL105.<br><br>**Conclusion:** validator: Mail/Phone Reversal supported (10.1.2 credit list)<br><br>**Recorded review:** `da0ffbdb`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045209** (BR81_TS3_TC24)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)"*<br>**Goal:** Single rule broken: Mail/Phone Reversal sent on a BUYPASS ATL105 Kentucky EBT card (transaction not supported) → declined<br>**File:** `TD-TC-045209.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `test_objective (Mail/Phone Reversal not supported)`<br><br>**Step 2: What the test data sends / setup.** `Prompt Code C073, Mail/Phone Reversal on an EBT card, expected decline` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C4 (30-11): opened TD-TC-045209.json and ATL105 10.5.3 (EBT supported transaction types: food stamp / cash benefit purchase, reversal (void), return, balance inquiry, voucher, TOR, void of return - no Mail/Phone Reversal); the premise is in ATL105.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator: Mail/Phone Reversal supported (10.1.2 credit list)

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**Main**<br>`TC-045125`

</td>
<td align="left" valign="top">

**Validator (framework) finding rejected**<br>(no TD change for this finding)

</td>
<td align="left" valign="top">

**Segment 100 / 111 / 130 / 105 value breaks an ATL105 rule (trained validator).**<br><br>Worklist main C5 (30-11): opened TD-TC-045125.json and Appendix E ('073 EBT food stamps EBT' is a financial prompt card type); 0073 is valid for the Kentucky EBT BR.<br><br>**Conclusion:** validator wants Card Type 020 (Credit)<br><br>**Recorded review:** `e65052c2`; **REJECTED**; confidence `medium`<br>**Evidence:** [Recorded AI review and source evidence](<../../../../30_11_11_full_run_output/kentucky_ebt/Kentucky_EBT_Defect_Demo_Sheet.md#ai-review-copilot---recorded-in-the-atl105-knowledge-base>)

</td>
<td align="left" valign="top">

**Test case:** **TC-045125** (BR81_TS1_TC4)<br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Goal:** Happy path: Purchase/Capture approved<br>**File:** `TD-TC-045125.json`, status `pending_sme`<br><br>**Step 1: What the TC carries.** `Segment 100 → Prompt Code`<br><br>**Step 2: What the test data sends / setup.** `0073` ✅ *intended violation / documented setup preserved*<br><br>**Step 3: Conclusion.** Worklist main C5 (30-11): opened TD-TC-045125.json and Appendix E ('073 EBT food stamps EBT' is a financial prompt card type); 0073 is valid for the Kentucky EBT BR.<br>❌→✅ **Reported finding**: rejected for this reviewed example; no correction to its intended negative value or documented host setup.<br><br>**Step 4: Action.** validator wants Card Type 020 (Credit)

</td>
</tr>
</tbody>
</table>
