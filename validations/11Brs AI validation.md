# 11Brs AI validation

AI Dev run of **08-12-2026** - 11 BRs (`C:\Users\F5QGZOJ\Downloads\11_br`), **2,801 test cases**, **4,595 test-data files**, validated against **BUYPASS ATL105 2026-5** (MasterCard Fleet also against the Petroleum Industry Processing Specifications 2025-1). This document lists only test-data and test-design defects; coverage gaps, open items and execution-readiness items are in the full report (`AI_DEV_RUN_08-12-2026_11BR_DETAILED_VALIDATION_DEFECT_REPORT.md`). BRs are numbered BR1-BR11 in this document.


## 1. Improvements (fixed since the previous run, 02-12)

| Defect in the previous run (02-12) | Previous run (02-12) TCs | This run (08-12) | Evidence |
| --- | --- | --- | --- |
| EMV chip transactions for cards §10.14.2.3 does not list (EBT, stored value, check, loyalty) | 778 | **0** ✅ | no EMV request in the 7 non-EMV BRs |
| Credential-on-File (`10`) outside Visa/MC/Discover/Amex credit (App. J fn 2) | 312 | **0** ✅ | entry mode `10` only in MasterCard Credit |
| Debit rule (§10.2.5.2, p.105) cited for EBT / SV / proprietary / check / loyalty follow-ons | 1197 | **0** ✅ | no `(follow-on, p.105)` citation |
| Stored-value Activate / Deactivate / Recharge without an amount | 85 | **0** ✅ | K/L/Q legs carry Nonfuel Amount `1500` |
| Stored-value Balance Merge / Replace Card without Table 008 | 57 | **0** ✅ | M/N legs carry Table 008 (19-digit second card) |
| Negatives omitting Segment 145 / 103 where not required (MasterCard Fleet; the three EBT BRs) | 5 | **0** ✅ | no such negatives |
| MasterCard Fleet negatives breaking more than one rule | 2 | **0** ✅ | — |
| TeleCheck MICR Data random letters | 118 | 33 legs 🟢 | most MICR lines are now TAC format |
| Scenarios without TCs | 40–61 % | 25–53 % 🟢 | every BR now has a smaller share of planned scenarios without TCs |


## 2. Regressions (new in this run)

| Regression | BRs | TCs | Root cause |
| --- | --- | --- | --- |
| EMV Chip Data = 999-character random placeholder | 4 (MC Credit, MC Fleet, Maestro, Valero) | 455 | `fact_resolution.json` missing in the generator input |
| Totals Card Label / counts = placeholders | 11 | 392 | same missing input (`CARD_LABEL_MISSING`) |
| Provisional card data breaks Track 2 / SV / check layouts | 10 | 1275 | `CARD_PROFILE_MISSING` filled with element-maximum random digits |
| PIN block missing on PIN-debit / EBT | 4 | 727 | PIN marked `CONDITIONAL_FIELD_OMITTED` |
| Keyed loyalty legs send track data | 1 | 21 | card profile placeholder |
| TeleCheck Authorization Only family / Network Token response | 1 | 48 / 4 | generic templates applied to checks |
| Producer verification rejects whole BRs (MC Fleet, Loyalty) - readiness, not in the defect table | 2 | 463 | verifier cannot evaluate a rule (`RULE_CHECK_UNEVALUABLE`) |
| No `needs_client_input` / `ready` TC at all - readiness, not in the defect table | 11 | 2,801 | status assignment |


## 3. Status of the BRs (this run)

| BR | Network / program | Folder | TCs | Test-data files | Positive / Negative | Scenarios with TCs | TC status | Producer verification | Ready to run | TCs with a defect | Main defects |
| --- | --- | --- | ---: | ---: | --- | --- | --- | --- | --- | ---: | --- |
| BR1 | MasterCard Credit | `mastercard_credit` | 599 | 1033 | 396 / 203 | 102 of 170 | `pending_sme` 578, `blocked_verification` 21 | `PASS` 578, `REJECTED_FINAL` 21 | 0 of 599 | 225 (38%) | EMV chip data is a placeholder; Totals category data are placeholders; Void-of-Return precondition is 'any' |
| BR2 | MasterCard Fleet | `mastercard_fleet` | 371 | 554 | 286 / 85 | 85 of 177 | `blocked_verification` 371 | `REJECTED_FINAL` 371 | 0 of 371 | 196 (53%) | EMV chip data is a placeholder; Provisional card data breaks the card layout; Totals category data are placeholders |
| BR3 | Valero Proprietary | `valero_proprietary` | 344 | 587 | 238 / 106 | 77 of 103 | `pending_sme` 344 | `PASS` 344 | 0 of 344 | 220 (64%) | Provisional card data breaks the card layout; EMV chip data is a placeholder; Totals category data are placeholders |
| BR4 | ECA/TeleCheck Service Check | `telecheck_check` | 134 | 174 | 114 / 20 | 28 of 44 | `pending_sme` 134 | `PASS` 134 | 0 of 134 | 134 (100%) | Provisional card data breaks the card layout; Wrong Card Type in Prompt Code; Contactless / mobile entry modes for a paper check |
| BR5 | InComm Stored Value | `incomm_stored_value` | 238 | 390 | 184 / 54 | 72 of 152 | `pending_sme` 238 | `PASS` 238 | 0 of 238 | 238 (100%) | Provisional card data breaks the card layout; Totals category data are placeholders; AVS / CVV option tests for a non-credit card |
| BR6 | ESI Loyalty (Canada) Stored Value | `esi_loyalty_canada_stored_value` | 231 | 379 | 177 / 54 | 68 of 140 | `pending_sme` 231 | `PASS` 231 | 0 of 231 | 231 (100%) | Provisional card data breaks the card layout; Wrong Card Type in Prompt Code; Totals category data are placeholders |
| BR7 | First Data Loyalty Solutions Loyalty | `fdls_loyalty` | 92 | 152 | 68 / 24 | 20 of 36 | `blocked_verification` 92 | `REJECTED_FINAL` 92 | 0 of 92 | 92 (100%) | Entry-mode variants are duplicates; Provisional card data breaks the card layout; Keyed loyalty test sends track data |
| BR8 | A Toda Hora Banco Popular EBT | `atoda_ebt` | 149 | 241 | 111 / 38 | 36 of 60 | `pending_sme` 149 | `PASS` 149 | 0 of 149 | 147 (99%) | PIN block missing; Provisional card data breaks the card layout; Totals category data are placeholders |
| BR9 | Maestro Direct Debit | `maestro_debit` | 345 | 603 | 247 / 98 | 78 of 126 | `pending_sme` 321, `blocked_verification` 24 | `PASS` 321, `REJECTED_FINAL` 24 | 0 of 345 | 344 (100%) | PIN block missing; Provisional card data breaks the card layout; EMV chip data is a placeholder |
| BR10 | Transactive EBT (Texas) EBT | `transactive_ebt` | 149 | 241 | 111 / 38 | 36 of 60 | `pending_sme` 149 | `PASS` 149 | 0 of 149 | 147 (99%) | PIN block missing; Provisional card data breaks the card layout; Totals category data are placeholders |
| BR11 | Deluxe EBT | `deluxe_ebt` | 149 | 241 | 111 / 38 | 36 of 60 | `pending_sme` 149 | `PASS` 149 | 0 of 149 | 147 (99%) | PIN block missing; Provisional card data breaks the card layout; Totals category data are placeholders |


**No BR is executable:** 0 of 2,801 TCs are `ready`; every TC is `pending_sme` or `blocked_verification`, and none has the contract status `needs_client_input` although all of them carry awaited client values (Terminal ID at least).


## 4. Defects per BR

| BR | Network / program | TCs | S.No | Test data defects | Test design defects | Defect rows | TCs with a defect |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| BR1 | MasterCard Credit | 599 | 1–4 | 2 | 2 | 4 | 225 (38%) |
| BR2 | MasterCard Fleet | 371 | 5–10 | 4 | 2 | 6 | 196 (53%) |
| BR3 | Valero Proprietary | 344 | 11–15 | 3 | 2 | 5 | 220 (64%) |
| BR4 | ECA/TeleCheck Service Check | 134 | 16–27 | 5 | 7 | 12 | 134 (100%) |
| BR5 | InComm Stored Value | 238 | 28–32 | 2 | 3 | 5 | 238 (100%) |
| BR6 | ESI Loyalty (Canada) Stored Value | 231 | 33–38 | 3 | 3 | 6 | 231 (100%) |
| BR7 | First Data Loyalty Solutions Loyalty | 92 | 39–45 | 3 | 4 | 7 | 92 (100%) |
| BR8 | A Toda Hora Banco Popular EBT | 149 | 46–53 | 4 | 4 | 8 | 147 (99%) |
| BR9 | Maestro Direct Debit | 345 | 54–61 | 4 | 4 | 8 | 344 (100%) |
| BR10 | Transactive EBT (Texas) EBT | 149 | 62–69 | 4 | 4 | 8 | 147 (99%) |
| BR11 | Deluxe EBT | 149 | 70–77 | 4 | 4 | 8 | 147 (99%) |
| **Total** |  | 2801 | 1–77 | 38 | 39 | 77 | 2,121 (76%) |


## 5. Defect patterns across the run

| Pattern | Type | vs previous run (02-12) | BRs | TCs | S.No |
| --- | --- | --- | --- | ---: | --- |
| Provisional card data breaks the card layout | Test data | 🔴 Regression vs 02-12 | BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 1275 | 7, 13, 17, 29, 34, 40, 47, 56, 63, 71 |
| PIN block missing | Test data | 🔴 Regression vs 02-12 | BR8, BR9, BR10, BR11 | 727 | 48, 57, 64, 72 |
| EMV chip data is a placeholder | Test data | 🔴 Regression vs 02-12 | BR1, BR2, BR3, BR9 | 455 | 1, 5, 11, 54 |
| Totals category data are placeholders | Test data | 🔴 Regression vs 02-12 | BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 392 | 2, 6, 12, 16, 28, 33, 39, 46, 55, 62, 70 |
| Wrong Card Type in Prompt Code | Test data | 🟠 Still open from 02-12 | BR4, BR6 | 291 | 18, 35 |
| Void-of-Return precondition is 'any' | Test design | 🟡 Present in 02-12 too, not reported before | BR1, BR3, BR8, BR9, BR10, BR11 | 165 | 3, 14, 52, 60, 68, 76 |
| Entry-mode variants are duplicates | Test design | 🟡 Present in 02-12 too, not reported before | BR7 | 84 | 44 |
| AVS / CVV option tests for a non-credit card | Test design | 🟡 Present in 02-12 too, not reported before | BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 68 | 26, 31, 37, 43, 51, 59, 67, 75 |
| Contactless / mobile entry modes for a paper check | Test design | 🟡 Present in 02-12 too, not reported before | BR4 | 60 | 23 |
| Authorization Only generated for checks | Test design | 🆕 New in 08-12 | BR4 | 48 | 22 |
| Unsupported transaction generated as a positive | Test design | 🟡 Present in 02-12 too, not reported before (BR2); 🟠 Still open from 02-12 (BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11) | BR2, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 43 | 9, 21, 30, 36, 42, 50, 58, 66, 74 |
| MICR data is not a MICR line | Test data | 🟢 Improved, still open | BR4 | 33 | 19 |
| Follow-on expiry kept in MMYY | Test data | 🔺 Re-classified: open item → defect | BR2 | 32 | 8 |
| Manually keyed check without driver's licence / check number | Test data | 🟡 Present in 02-12 too, not reported before | BR4 | 30 | 20 |
| EBT Data Segment misused | Test data | 🟡 Present in 02-12 too, not reported before | BR8, BR10, BR11 | 24 | 49, 65, 73 |
| Keyed loyalty test sends track data | Test data | 🔴 Regression vs 02-12 | BR7 | 21 | 41 |
| Follow-on transaction sent without its original | Test design | 🟡 Present in 02-12 too, not reported before | BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 19 | 10, 15, 27, 32, 38, 45, 53, 61, 69, 77 |
| Network Token response expected for a check | Test design | 🆕 New in 08-12 | BR4 | 4 | 24 |
| Negative test breaks more than one rule | Test design | 🟠 Still open from 02-12 | BR1 | 2 | 4 |
| Negative test expects approval | Test design | 🟡 Present in 02-12 too, not reported before | BR4 | 1 | 25 |


## 6. Defect table (S.No continues from one BR to the next)

Only **test data defects** and **test design defects** are listed. Columns: **S.No · Test cases / test data included · Defect type · Description · Example test data**. The tag under the defect type compares with the previous run (02-12): 🔴 regression, 🆕 new, 🟠 still open, 🟡 present before but not reported, 🔺 open item now a defect, 🟢 improved but still open. The full TC list per S.No is in `BR11_Run_08-12_Validation_Evidence\11Brs_AI_validation_defect_register.csv`.


### BR1 - MasterCard Credit (S.No 1-4)

Folder `11_br\mastercard_credit` · 599 TCs · 1033 test-data files · build `mastercard_credit-7fc16a2dc9`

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

**143 TCs**<br>TC-001211<br>TC-001213 to TC-001220 (8 TCs)<br>TC-001222 to TC-001232 (11 TCs)<br>TC-001234 to TC-001236 (3 TCs)<br>TC-001238 to TC-001240 (3 TCs)<br>TC-001242 to TC-001249 (8 TCs)<br>TC-001251 to TC-001261 (11 TCs)<br>TC-001263 to TC-001265 (3 TCs)<br>TC-001267 to TC-001268 (2 TCs)<br>TC-001468 to TC-001480 (13 TCs)<br>TC-001482 to TC-001496 (15 TCs)<br>TC-001498 to TC-001499 (2 TCs)<br>TC-001633 to TC-001639 (7 TCs)<br>TC-001641 to TC-001648 (8 TCs)<br>TC-001650<br>TC-001699 to TC-001700 (2 TCs)<br>TC-001702 to TC-001704 (3 TCs)<br>TC-001706<br>… + 41 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV chip data is a placeholder)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every EMV request carries a random 999-character placeholder instead of EMV chip data.**<br><br>**Element 190 EMV Chip Data** (p.478): *"EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included"*; the element is binary (*"All fields after the table length are in binary format"*).<br><br>**147 EMV legs in 143 TCs** send `EMVChipData` = 999 decimal digits (odd length, so not even binary/hex, no TLV, no AID), `EMVChipDataLength` = `999`, Segment 130 Length `2034` (`2035` in one negative), and `EMVAdditionalInformation` = 984 random letters/digits. The sidecar records the value as `awaiting_client_value` with replaceWith *"required spec input …\fact_resolution.json is missing or invalid"* - a generator build error, not a run-time expression the harness could substitute.<br><br>**Effect:** every EMV positive will be rejected at the chip-data layer and no EMV negative can isolate its target rule. The producer's release gate still reports `PLACEHOLDER_IN_MESSAGE = 0`.<br><br>**Prior run (02-12):** 0 such legs - chip data was BCD-length-prefixed TLV.<br><br>**Fix:** restore `fact_resolution.json` / the EMV profile in the build input, regenerate, and make `PLACEHOLDER_IN_MESSAGE` fail on any `awaiting_client_value` whose replaceWith is an error text.

</td>
<td align="left" valign="top">

**Test case:** **TC-001211** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-001211.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001211.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit); **Account Number** = `5193551182961217` (16 digits); **Card Discretionary Block Data** = `300620102903748` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012111`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0871109815773866829538915912…` (999 characters) ❌; EMV Additional Information = `XPXZRQBX814S3CAQ0ZNJ…` (984 chars).<br><br>**What is wrong.** EMV Chip Data is not EMV data (no TLV, no 9F06/84 AID, odd length); Chip Data Length and Segment 130 Length are derived from the placeholder.<br><br>**Corrected version.** BCD length prefix + TLV built from the EMV profile (e.g. 9F26, 9F27, 9F10, 9F37, 9F36, 95, 9A, 9C, 9F02, 5F2A, 82, 9F1A, 9F33, 9F34, 9F35, 84/9F06), Chip Data Length = binary byte count.

</td>
</tr>

<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**74 TCs**<br>TC-001229 to TC-001230 (2 TCs)<br>TC-001258 to TC-001259 (2 TCs)<br>TC-001290 to TC-001291 (2 TCs)<br>TC-001318 to TC-001319 (2 TCs)<br>TC-001345 to TC-001346 (2 TCs)<br>TC-001372 to TC-001373 (2 TCs)<br>TC-001404 to TC-001405 (2 TCs)<br>TC-001431 to TC-001432 (2 TCs)<br>TC-001450 to TC-001451 (2 TCs)<br>TC-001464 to TC-001465 (2 TCs)<br>TC-001478 to TC-001480 (3 TCs)<br>TC-001494 to TC-001496 (3 TCs)<br>TC-001510 to TC-001512 (3 TCs)<br>TC-001525 to TC-001527 (3 TCs)<br>TC-001540 to TC-001542 (3 TCs)<br>TC-001555 to TC-001557 (3 TCs)<br>TC-001570 to TC-001572 (3 TCs)<br>TC-001585 to TC-001587 (3 TCs)<br>… + 30 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 74 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **CC**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-001229** (BR1_TS1_TC18)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-001229.step1.purchase.json`, `TD-TC-001229.step2.reversal.json`, `TD-TC-001229.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001229.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `7740` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (CC), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**40 TCs**<br>TC-001634 to TC-001638 (5 TCs)<br>TC-001643 to TC-001647 (5 TCs)<br>TC-001652 to TC-001656 (5 TCs)<br>TC-001660 to TC-001664 (5 TCs)<br>TC-001668 to TC-001672 (5 TCs)<br>TC-001676 to TC-001680 (5 TCs)<br>TC-001684 to TC-001688 (5 TCs)<br>TC-001692 to TC-001696 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**48 void legs in 40 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason.<br><br>**Prior run (02-12):** present (42 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

**Test case:** **TC-001636** (BR1_TS21_TC4)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-001636.step1.return.json`, `TD-TC-001636.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001636.step1.return.json, return):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `7` + `020` (Merchandise return, Credit); **Account Number** = `5149718265216034` (16 digits); **Card Discretionary Block Data** = `300720181048373` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `016361`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `4710077722359232126268420320…` (999 characters); EMV Additional Information = `QCXUPV1XKL2QZ2JQD8EN…` (984 chars).<br><br>**Step 2 (TD-TC-001636.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `078`.** **Prompt Code** = `U` + `020` (Void of a Merchandise Return, Credit); **Account Number** = `5149718265216034` (16 digits); **Card Discretionary Block Data** = `3007` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `016361`; **Approval Number** = `O1BUQA`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-001838 to TC-001839 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Negative test breaks more than one rule)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Negative TCs that should break exactly one rule break several.**<br><br>TC-001838 (target: invalid Variable Information Indicator `AAA`) also sends Table `AAA` with Length `001` for 2 characters and changes Table 005 to `000`; TC-001839 (target: Variable Information one byte over 982) puts the 983 characters into **Table 005** (POS Entry Mode destroyed, Table 005 Length blank) and sends Segment 111 Length `1019` (4 digits; recalculated 1020; Element 84 allows 3 digits for Segment 111, p.406-407).<br><br>**2 TCs**.<br><br>**Prior run (02-12):** same defect (S18, 3 TCs) - still open.<br><br>**Fix:** mutate only the target field on a valid message; recompute lengths.

</td>
<td align="left" valign="top">

**Test case:** **TC-001839** (BR1_TS30_TC1)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Variable Information one byte over its documented maximum length → declined*<br><br>**File:** `TD-TC-001839.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001839.json):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `079`.** **Prompt Code** = `E` + `020` (Balance Inquiry, Credit); **Account Number** = `5120059711968081` (16 digits); **Card Discretionary Block Data** = `310420195359216` (15 chars); **Encrypted PIN Block** = (not sent); **Sequence Number** = `018391`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `1019`:**<br>• Table `005` = `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA…` ❌<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0847705314483410856196945944…` (999 characters); EMV Additional Information = `DIFADBN01UGC4Z72EYUI…` (984 chars).<br><br>**What is wrong.** Mutation also breaks Table 005, its length and the Segment 111 length.<br><br>**Corrected version.** Keep Table 005 = `071`; add a separate table carrying 983 characters; recompute lengths.

</td>
</tr>

</tbody>
</table>


### BR2 - MasterCard Fleet (S.No 5-10)

Folder `11_br\mastercard_fleet` · 371 TCs · 554 test-data files · build `mastercard_fleet-8107e584fe`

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

5

</td>
<td align="left" valign="top">

**100 TCs**<br>TC-000391<br>TC-000393 to TC-000400 (8 TCs)<br>TC-000402 to TC-000412 (11 TCs)<br>TC-000414 to TC-000416 (3 TCs)<br>TC-000418 to TC-000425 (8 TCs)<br>TC-000427 to TC-000437 (11 TCs)<br>TC-000439 to TC-000440 (2 TCs)<br>TC-000583 to TC-000590 (8 TCs)<br>TC-000592 to TC-000601 (10 TCs)<br>TC-000603 to TC-000604 (2 TCs)<br>TC-000655 to TC-000656 (2 TCs)<br>TC-000658 to TC-000660 (3 TCs)<br>TC-000662<br>TC-000678 to TC-000679 (2 TCs)<br>TC-000685 to TC-000686 (2 TCs)<br>TC-000692 to TC-000693 (2 TCs)<br>TC-000699 to TC-000700 (2 TCs)<br>TC-000706 to TC-000709 (4 TCs)<br>… + 18 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV chip data is a placeholder)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every EMV request carries a random 999-character placeholder instead of EMV chip data.**<br><br>**Element 190 EMV Chip Data** (p.478): *"EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included"*; the element is binary (*"All fields after the table length are in binary format"*).<br><br>**100 EMV legs in 100 TCs** send `EMVChipData` = 999 decimal digits (odd length, so not even binary/hex, no TLV, no AID), `EMVChipDataLength` = `999`, Segment 130 Length `2034` (`2035` in one negative), and `EMVAdditionalInformation` = 984 random letters/digits. The sidecar records the value as `awaiting_client_value` with replaceWith *"required spec input …\fact_resolution.json is missing or invalid"* - a generator build error, not a run-time expression the harness could substitute.<br><br>**Effect:** every EMV positive will be rejected at the chip-data layer and no EMV negative can isolate its target rule. The producer's release gate still reports `PLACEHOLDER_IN_MESSAGE = 0`.<br><br>**Prior run (02-12):** 0 such legs - chip data was BCD-length-prefixed TLV.<br><br>**Fix:** restore `fact_resolution.json` / the EMV profile in the build input, regenerate, and make `PLACEHOLDER_IN_MESSAGE` fail on any `awaiting_client_value` whose replaceWith is an error text.

</td>
<td align="left" valign="top">

**Test case:** **TC-000391** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-000391.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000391.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130).<br>**Segment 100, Length `088`.** **Prompt Code** = `0` + `080` (POS Purchase/Capture, MasterCard fleet); **Account Number** = `5561441858507003` (16 digits); **Card Discretionary Block Data** = `29032014883910689312` (20 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `003911`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `9060042148990508985543971620…` (999 characters) ❌; EMV Additional Information = `S6KXPIA1QC1V6AWD9F8L…` (984 chars).<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** EMV Chip Data is not EMV data (no TLV, no 9F06/84 AID, odd length); Chip Data Length and Segment 130 Length are derived from the placeholder.<br><br>**Corrected version.** BCD length prefix + TLV built from the EMV profile (e.g. 9F26, 9F27, 9F10, 9F37, 9F36, 95, 9A, 9C, 9F02, 5F2A, 82, 9F1A, 9F33, 9F34, 9F35, 84/9F06), Chip Data Length = binary byte count.

</td>
</tr>

<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**35 TCs**<br>TC-000407 to TC-000408 (2 TCs)<br>TC-000432 to TC-000433 (2 TCs)<br>TC-000460 to TC-000461 (2 TCs)<br>TC-000499 to TC-000500 (2 TCs)<br>TC-000524 to TC-000525 (2 TCs)<br>TC-000549 to TC-000550 (2 TCs)<br>TC-000574 to TC-000575 (2 TCs)<br>TC-000589 to TC-000590 (2 TCs)<br>TC-000600 to TC-000601 (2 TCs)<br>TC-000611 to TC-000612 (2 TCs)<br>TC-000621 to TC-000622 (2 TCs)<br>TC-000631 to TC-000632 (2 TCs)<br>TC-000641 to TC-000642 (2 TCs)<br>TC-000651 to TC-000652 (2 TCs)<br>TC-000656<br>TC-000660<br>TC-000664<br>TC-000667<br>… + 3 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 35 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **FL**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-000407** (BR1_TS1_TC15)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-000407.step1.purchase.json`, `TD-TC-000407.step2.reversal.json`, `TD-TC-000407.step3.totals.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000407.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `5109` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (FL), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**40 TCs**<br>TC-000463<br>TC-000469 to TC-000477 (9 TCs)<br>TC-000502<br>TC-000592<br>TC-000603<br>TC-000613 to TC-000614 (2 TCs)<br>TC-000623 to TC-000624 (2 TCs)<br>TC-000633<br>TC-000643<br>TC-000653<br>TC-000665<br>TC-000668<br>TC-000712 to TC-000720 (9 TCs)<br>TC-000752 to TC-000760 (9 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **35 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br>• **7 TCs**: follow-on legs (reversal / completion / cancellation / TOR) repeat the 51-character provisional discretionary data instead of the 4-digit expiry. PIPS 2025-1 §7.1.11 (p.53): *"Card data provided in a follow-on transaction must be partial Track 2 Data"* (PAN `=` YYMM).<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-000469** (BR1_TS3_TC26)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides*<br><br>**File:** `TD-TC-000469.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000469.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `080` (POS Purchase/Capture, MasterCard fleet); **Account Number** = `614672405508376903957197` (24 digits) ❌; **Card Discretionary Block Data** = `805263675182012634250471837337…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `004691`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `97249280014606857609117877755`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**32 TCs**<br>TC-000514 to TC-000517 (4 TCs)<br>TC-000519 to TC-000524 (6 TCs)<br>TC-000539 to TC-000542 (4 TCs)<br>TC-000544 to TC-000549 (6 TCs)<br>TC-000626 to TC-000631 (6 TCs)<br>TC-000636 to TC-000641 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on expiry kept in MMYY)<br><br>🔺 **Re-classified: open item → defect**

</td>
<td align="left" valign="top">

**Follow-ons of keyed MasterCard Fleet originals repeat the keyed MMYY expiry instead of YYMM.**<br><br>**PIPS 2025-1 §7.1.11 Track Support Requirements** (p.53): *"Card data provided in a follow-on transaction must be partial Track 2 Data … Partial Track 2 Data consists of the Primary Account Number, followed by "=" sign … followed by the 4-digit expiration date (Storage format: YYMM)."* ATL105 §10.1.8.2 (p.94-95) says the same for MasterCard Fleet.<br><br>**36 follow-on legs in 32 TCs** (originals keyed `01x`/`79x`) send e.g. `0231` - read as YYMM that is month 31. The MasterCard Credit BR of the same run converts correctly (`0330` → `3003`).<br><br>**Prior run (02-12):** raised as an SME open item (S36, 66 TCs). PIPS §7.1.11 now settles it for the fleet card, so it is a defect.<br><br>**Fix:** convert MMYY to YYMM on follow-ons.

</td>
<td align="left" valign="top">

**Test case:** **TC-000519** (BR1_TS5_TC10)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved*<br><br>**Files:** `TD-TC-000519.step1.purchase.json`, `TD-TC-000519.step2.reversal.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000519.step1.purchase.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `072`.** **Prompt Code** = `0` + `080` (POS Purchase/Capture, MasterCard fleet); **Account Number** = `5560925944453306` (16 digits); **Card Discretionary Block Data** = `1230` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `005191`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 2 (TD-TC-000519.step2.reversal.json, reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `078`.** **Prompt Code** = `8` + `080` (Purchase reversal, MasterCard fleet); **Account Number** = `5560925944453306` (16 digits); **Card Discretionary Block Data** = `1230` (4 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `005191`; **Approval Number** = `A8ZB2N`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** Follow-on CDBD is the MMYY value of the keyed original.<br><br>**Corrected version.** Follow-on CDBD = YYMM (e.g. `0231` → `3102`).

</td>
</tr>

<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**5 TCs**<br>TC-000478 to TC-000482 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>PIPS 2025-1 §7.1.1 (p.51) lists the supported transactions; it does not include `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation.<br><br>**5 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 16 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-000478** (BR1_TS3_TC35)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-000478.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000478.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `088`.** **Prompt Code** = `6` + `080` (Mail/Phone Purchase, MasterCard fleet); **Account Number** = `5561483481173498` (16 digits); **Card Discretionary Block Data** = `31091014315297224312` (20 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `004781`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**1 TC**<br>TC-000480<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**1 TC**: TC-000480.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-000480** (BR1_TS3_TC37)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-000480.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000480.json, cancellation):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `072`.** **Prompt Code** = `S` + `080` (Cancellation, MasterCard fleet); **Account Number** = `5533730170717067` (16 digits); **Card Discretionary Block Data** = `3109` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `004801`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR3 - Valero Proprietary (S.No 11-15)

Folder `11_br\valero_proprietary` · 344 TCs · 587 test-data files · build `valero_proprietary-cbdd09fa89`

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

11

</td>
<td align="left" valign="top">

**89 TCs**<br>TC-000794<br>TC-000796 to TC-000801 (6 TCs)<br>TC-000803 to TC-000811 (9 TCs)<br>TC-000814 to TC-000815 (2 TCs)<br>TC-000817 to TC-000818 (2 TCs)<br>TC-000820 to TC-000825 (6 TCs)<br>TC-000827 to TC-000835 (9 TCs)<br>TC-000838 to TC-000839 (2 TCs)<br>TC-000841<br>TC-000971 to TC-000978 (8 TCs)<br>TC-000980<br>TC-000982 to TC-000989 (8 TCs)<br>TC-000991<br>TC-001058 to TC-001064 (7 TCs)<br>TC-001067 to TC-001073 (7 TCs)<br>TC-001133 to TC-001134 (2 TCs)<br>TC-001140 to TC-001141 (2 TCs)<br>TC-001147 to TC-001148 (2 TCs)<br>… + 13 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV chip data is a placeholder)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every EMV request carries a random 999-character placeholder instead of EMV chip data.**<br><br>**Element 190 EMV Chip Data** (p.478): *"EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included"*; the element is binary (*"All fields after the table length are in binary format"*).<br><br>**89 EMV legs in 89 TCs** send `EMVChipData` = 999 decimal digits (odd length, so not even binary/hex, no TLV, no AID), `EMVChipDataLength` = `999`, Segment 130 Length `2034` (`2035` in one negative), and `EMVAdditionalInformation` = 984 random letters/digits. The sidecar records the value as `awaiting_client_value` with replaceWith *"required spec input …\fact_resolution.json is missing or invalid"* - a generator build error, not a run-time expression the harness could substitute.<br><br>**Effect:** every EMV positive will be rejected at the chip-data layer and no EMV negative can isolate its target rule. The producer's release gate still reports `PLACEHOLDER_IN_MESSAGE = 0`.<br><br>**Prior run (02-12):** this BR had no EMV tests - the EMV family is new in this run (Valero is not named in §10.14.2.3, so its EMV support also needs SME confirmation).<br><br>**Fix:** restore `fact_resolution.json` / the EMV profile in the build input, regenerate, and make `PLACEHOLDER_IN_MESSAGE` fail on any `awaiting_client_value` whose replaceWith is an error text.

</td>
<td align="left" valign="top">

**Test case:** **TC-000794** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-000794.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000794.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `050` (POS Purchase/Capture, Valero Energy Corporation (proprietary)); **Account Number** = `476036208034218442214267` (24 digits); **Card Discretionary Block Data** = `302833257783522672399035880644…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `007941`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `1989428793555751369754211642…` (999 characters) ❌; EMV Additional Information = `LY1QA59ML2COU144XDIS…` (984 chars).<br><br>**What is wrong.** EMV Chip Data is not EMV data (no TLV, no 9F06/84 AID, odd length); Chip Data Length and Segment 130 Length are derived from the placeholder.<br><br>**Corrected version.** BCD length prefix + TLV built from the EMV profile (e.g. 9F26, 9F27, 9F10, 9F37, 9F36, 95, 9A, 9C, 9F02, 5F2A, 82, 9F1A, 9F33, 9F34, 9F35, 84/9F06), Chip Data Length = binary byte count.

</td>
</tr>

<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**51 TCs**<br>TC-000808 to TC-000809 (2 TCs)<br>TC-000832 to TC-000833 (2 TCs)<br>TC-000859 to TC-000860 (2 TCs)<br>TC-000883 to TC-000884 (2 TCs)<br>TC-000905 to TC-000906 (2 TCs)<br>TC-000927 to TC-000928 (2 TCs)<br>TC-000949 to TC-000950 (2 TCs)<br>TC-000967 to TC-000968 (2 TCs)<br>TC-000977 to TC-000978 (2 TCs)<br>TC-000988 to TC-000989 (2 TCs)<br>TC-000999 to TC-001000 (2 TCs)<br>TC-001009 to TC-001010 (2 TCs)<br>TC-001019 to TC-001020 (2 TCs)<br>TC-001029 to TC-001030 (2 TCs)<br>TC-001039 to TC-001040 (2 TCs)<br>TC-001047 to TC-001048 (2 TCs)<br>TC-001063 to TC-001064 (2 TCs)<br>TC-001072 to TC-001073 (2 TCs)<br>… + 15 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 51 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **PR**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-000808** (BR1_TS1_TC14)<br><br>**Name:** *BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-000808.step1.purchase.json`, `TD-TC-000808.step2.reversal.json`, `TD-TC-000808.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000808.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `3230` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (PR), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**93 TCs**<br>TC-000842<br>TC-000844 to TC-000850 (7 TCs)<br>TC-000852 to TC-000861 (10 TCs)<br>TC-000863 to TC-000864 (2 TCs)<br>TC-000866<br>TC-000868 to TC-000869 (2 TCs)<br>TC-000871 to TC-000876 (6 TCs)<br>TC-000878 to TC-000885 (8 TCs)<br>TC-000887 to TC-000888 (2 TCs)<br>TC-000890<br>TC-000993 to TC-001001 (9 TCs)<br>TC-001003 to TC-001011 (9 TCs)<br>TC-001055<br>TC-001076 to TC-001082 (7 TCs)<br>TC-001084 to TC-001090 (7 TCs)<br>TC-001116 to TC-001117 (2 TCs)<br>TC-001121 to TC-001122 (2 TCs)<br>TC-001135 to TC-001136 (2 TCs)<br>… + 14 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **93 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-000842** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-000842.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000842.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `050` (POS Purchase/Capture, Valero Energy Corporation (proprietary)); **Account Number** = `900517037435727092139134` (24 digits) ❌; **Card Discretionary Block Data** = `663976414977483722356183679165…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `008421`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**35 TCs**<br>TC-001059 to TC-001063 (5 TCs)<br>TC-001068 to TC-001072 (5 TCs)<br>TC-001077 to TC-001081 (5 TCs)<br>TC-001085 to TC-001089 (5 TCs)<br>TC-001093 to TC-001097 (5 TCs)<br>TC-001101 to TC-001105 (5 TCs)<br>TC-001109 to TC-001113 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**42 void legs in 35 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason.<br><br>**Prior run (02-12):** present (31 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

**Test case:** **TC-001061** (BR1_TS17_TC6)<br><br>**Name:** *BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-001061.step1.return.json`, `TD-TC-001061.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001061.step1.return.json, return):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `7` + `050` (Merchandise return, Valero Energy Corporation (proprietary)); **Account Number** = `729800551417291920027732` (24 digits); **Card Discretionary Block Data** = `900578164672849995815511243539…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `010611`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `1431472251606457741500219064…` (999 characters); EMV Additional Information = `UGXGAWVNK4YD4HF1XQQ1…` (984 chars).<br><br>**Step 2 (TD-TC-001061.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `133`.** **Prompt Code** = `U` + `050` (Void of a Merchandise Return, Valero Energy Corporation (proprietary)); **Account Number** = `729800551417291920027732` (24 digits); **Card Discretionary Block Data** = `900578164672849995815511243539…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `010611`; **Approval Number** = `Y22IF8`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**1 TC**<br>TC-000867<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**1 TC**: TC-000867.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-000867** (BR1_TS3_TC22)<br><br>**Name:** *BUYPASS ATL105 Valero Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-000867.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000867.json, cancellation):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `S` + `050` (Cancellation, Valero Energy Corporation (proprietary)); **Account Number** = `376328669288614830388561` (24 digits); **Card Discretionary Block Data** = `442333408593032493696068689591…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `008671`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR4 - ECA/TeleCheck Service Check (S.No 16-27)

Folder `11_br\telecheck_check` · 134 TCs · 174 test-data files · build `telecheck_check-82ce5ea0a5`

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

16

</td>
<td align="left" valign="top">

**12 TCs**<br>TC-002383<br>TC-002414<br>TC-002434<br>TC-002454<br>TC-002471 to TC-002472 (2 TCs)<br>TC-002482 to TC-002483 (2 TCs)<br>TC-002493 to TC-002494 (2 TCs)<br>TC-002504 to TC-002505 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 12 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **ECA**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 8 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-002383** (BR1_TS1_TC10)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-002383.step1.purchase.json`, `TD-TC-002383.step2.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002383.step2.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `9607` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (ECA), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**134 TCs**<br>TC-002371<br>TC-002373 to TC-002375 (3 TCs)<br>TC-002377<br>TC-002379 to TC-002387 (9 TCs)<br>TC-002390 to TC-002391 (2 TCs)<br>TC-002393 to TC-002405 (13 TCs)<br>TC-002407 to TC-002409 (3 TCs)<br>TC-002412 to TC-002418 (7 TCs)<br>TC-002421 to TC-002422 (2 TCs)<br>TC-002424 to TC-002425 (2 TCs)<br>TC-002427 to TC-002429 (3 TCs)<br>TC-002432 to TC-002438 (7 TCs)<br>TC-002441 to TC-002442 (2 TCs)<br>TC-002444 to TC-002445 (2 TCs)<br>TC-002447 to TC-002449 (3 TCs)<br>TC-002452 to TC-002458 (7 TCs)<br>TC-002461 to TC-002462 (2 TCs)<br>TC-002464 to TC-002474 (11 TCs)<br>… + 54 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **67 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br>• **134 TCs**: the check Account Number is a 24-digit number that is neither the MICR line nor a driver's licence and differs from Segment 110 MICR Data. **Element 2** (p.364-365): *"All MICR data (scanned or manually entered) up to 23 bytes are included in this field. This data must also be included in MICR Data (Element No. 122)"*; ECA/TeleCheck positions 1–23 = *"MICR data or driver's license"*.<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-002371** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002371.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002371.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `620449960574665582753227` (24 digits) ❌; **Card Discretionary Block Data** = `610377381588095540164375087949…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023711`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T977790086A310262605792930154C855170` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**114 TCs**<br>TC-002371<br>TC-002373 to TC-002375 (3 TCs)<br>TC-002377<br>TC-002379 to TC-002381 (3 TCs)<br>TC-002383 to TC-002387 (5 TCs)<br>TC-002390 to TC-002391 (2 TCs)<br>TC-002393<br>TC-002395 to TC-002397 (3 TCs)<br>TC-002399<br>TC-002401 to TC-002405 (5 TCs)<br>TC-002407 to TC-002409 (3 TCs)<br>TC-002412 to TC-002418 (7 TCs)<br>TC-002421 to TC-002422 (2 TCs)<br>TC-002424 to TC-002425 (2 TCs)<br>TC-002427 to TC-002429 (3 TCs)<br>TC-002432 to TC-002438 (7 TCs)<br>TC-002441 to TC-002442 (2 TCs)<br>TC-002444 to TC-002445 (2 TCs)<br>… + 61 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Wrong Card Type in Prompt Code)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Prompt Code Card Type `041` is used; this card needs `046`.**<br><br>Appendix E (p.518/521) gives `041` = *Certegy (Formerly Telecredit) Check* and `046` = *ECA/TeleCheck Service*.<br><br>**114 positive TCs** (and every other financial leg of this BR) send Card Type `041`.<br><br>**Prior run (02-12):** same defect, 166 TCs.<br><br>**Fix:** Prompt Code card type `046`.

</td>
<td align="left" valign="top">

**Test case:** **TC-002371** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002371.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002371.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ❌; **Account Number** = `620449960574665582753227` (24 digits); **Card Discretionary Block Data** = `610377381588095540164375087949…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023711`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T977790086A310262605792930154C855170` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Card Type `041` belongs to another card program.<br><br>**Corrected version.** Prompt Code = transaction type + `046`.

</td>
</tr>

<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**33 TCs**<br>TC-002398 to TC-002402 (5 TCs)<br>TC-002466 to TC-002471 (6 TCs)<br>TC-002474<br>TC-002477 to TC-002482 (6 TCs)<br>TC-002485<br>TC-002488 to TC-002493 (6 TCs)<br>TC-002496<br>TC-002499 to TC-002504 (6 TCs)<br>TC-002507<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(MICR data is not a MICR line)<br><br>🟢 **Improved, still open**

</td>
<td align="left" valign="top">

**MICR Data in Segment 110 is random letters/digits, not a MICR line.**<br><br>**§12.9** (p.242-243): MICR readers send a *"Full MICR Line – TAC Format"* (`T999999999A999999999999999999C999999`) or *"RAW TOAD"* (`T123456780T0301 123D456D7O`).<br><br>**33 legs in 33 TCs** send e.g. `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8`.<br><br>**Prior run (02-12):** 118 TCs - improved, still open.<br><br>**Fix:** a TAC or TOAD MICR line consistent with the Account Number.

</td>
<td align="left" valign="top">

**Test case:** **TC-002398** (BR1_TS1_TC22)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002398.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002398.json, void_return):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `U` + `041` (Void of a Merchandise Return, Certegy (Formerly Telecredit) Check); **Account Number** = `185261008162576940196315` (24 digits); **Card Discretionary Block Data** = `684963199048654819971998284237…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023981`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `112`.** **MICR Data** = `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8` ❌; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** MICR Data is not MICR.<br><br>**Corrected version.** e.g. `T977790086A310262605792930154C855170` (TAC).

</td>
</tr>

<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**30 TCs**<br>TC-002425<br>TC-002427 to TC-002429 (3 TCs)<br>TC-002432<br>TC-002434 to TC-002438 (5 TCs)<br>TC-002441 to TC-002442 (2 TCs)<br>TC-002444<br>TC-002487 to TC-002496 (10 TCs)<br>TC-002511<br>TC-002515<br>TC-002519<br>TC-002523<br>TC-002527<br>TC-002530 to TC-002531 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Manually keyed check without driver's licence / check number)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Manually keyed check requests omit the driver's licence, state code and check number.**<br><br>**§10.8.1.2** (p.132): *"The following check processors require driver's license data and the alphabetical State Code … for check processing when manual data entry is used: • SCAN (ETC) • ECA/ TeleCheck® service"*; **§12.9** Check Number (p.244): *"Required for manually keyed check data."*<br><br>**37 keyed legs (30 TCs)** send Table 005 = `01x` with Driver's License, State Code and Check Number empty.<br><br>**Prior run (02-12):** 18 TCs, not reported.<br><br>**Fix:** keyed check = driver's licence + alphabetical State Code + check number.

</td>
<td align="left" valign="top">

**Test case:** **TC-002425** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved*<br><br>**File:** `TD-TC-002425.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002425.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `881829730464483848576224` (24 digits); **Card Discretionary Block Data** = `119498318907614128899960363057…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024251`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T844928547A681719011456212477C942740` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Keyed check without the identification the spec requires.<br><br>**Corrected version.** Driver's License `D1234567`, State Code `GA`, Check Number `1001` (MICR optional).

</td>
</tr>

<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002395 to TC-002397 (3 TCs)<br>TC-002399<br>TC-002401 to TC-002404 (4 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.8.2 (p.132) lists the supported transactions; it does not include `6` Mail/Phone Purchase, `7` Merchandise return, `8` Purchase reversal, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation, `Z` Time-out Reversal.<br><br>**8 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 8 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-002395** (BR1_TS1_TC19)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002395.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002395.json, moto_purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `041` (Mail/Phone Purchase, Certegy (Formerly Telecredit) Check); **Account Number** = `660393799711586607730637` (24 digits); **Card Discretionary Block Data** = `917818778602281389175494766023…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023951`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T343855994A875031778896155333C233140` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**48 TCs**<br>TC-002465 to TC-002474 (10 TCs)<br>TC-002476 to TC-002485 (10 TCs)<br>TC-002487 to TC-002496 (10 TCs)<br>TC-002498 to TC-002507 (10 TCs)<br>TC-002513 to TC-002516 (4 TCs)<br>TC-002525 to TC-002528 (4 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Authorization Only generated for checks)<br><br>🆕 **New in 08-12**

</td>
<td align="left" valign="top">

**A new Authorization Only family was generated for check processing.**<br><br>**§10.8.2 Supported Transaction Types** (p.132): *"The following transaction is supported for check processing: • Purchase"*.<br><br>**48 TCs** use Transaction Type `3` (POS Authorization Only): positives "Authorization Only → approved", "Authorization Only, then Purchase/Capture (completed for a higher/lower final amount)", totals flows, and negatives built on it (the negative cannot isolate its target because the base transaction is itself unsupported).<br><br>**Prior run (02-12):** 1 TC with `3` (a single "support to confirm" test) - this family is new.<br><br>**Fix:** remove the family (keep one "not supported → declined" negative).

</td>
<td align="left" valign="top">

**Test case:** **TC-002465** (BR1_TS5_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br><br>**File:** `TD-TC-002465.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002465.json, auth_only):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `041` (POS Authorization Only, Certegy (Formerly Telecredit) Check); **Account Number** = `872701971979550063965095` (24 digits); **Card Discretionary Block Data** = `530272312298384450439007511449…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024651`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T066873150A536903716522086480C527320` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Authorization Only is not a check transaction.<br><br>**Corrected version.** Purchase/Capture only.

</td>
</tr>

<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**60 TCs**<br>TC-002405<br>TC-002407 to TC-002409 (3 TCs)<br>TC-002412 to TC-002418 (7 TCs)<br>TC-002421 to TC-002422 (2 TCs)<br>TC-002424<br>TC-002445<br>TC-002447 to TC-002449 (3 TCs)<br>TC-002452 to TC-002458 (7 TCs)<br>TC-002461 to TC-002462 (2 TCs)<br>TC-002464<br>TC-002476 to TC-002485 (10 TCs)<br>TC-002498 to TC-002507 (10 TCs)<br>TC-002510<br>TC-002512<br>TC-002514<br>TC-002516<br>TC-002518<br>TC-002520<br>… + 6 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Contactless / mobile entry modes for a paper check)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Paper checks are "tapped": contactless MSR (`91`) and contactless mobile (`82`) entry modes are generated for check transactions.**<br><br>**§10.8.1** (p.132) defines only *"Swiped entry requirements"* (MICR data) and *"Manual entry requirements"* (driver's licence) for check processors.<br><br>**60 TCs** (names "Contactless Magnetic Stripe …" / "Contactless Mobile Commerce Device …").<br><br>**Prior run (02-12):** 93 TCs, not reported.<br><br>**Fix:** limit check entry modes to MICR read (`90x`) and keyed (`01x`).

</td>
<td align="left" valign="top">

**Test case:** **TC-002405** (BR1_TS2_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002405.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002405.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `856206178506450507261733` (24 digits); **Card Discretionary Block Data** = `232207566238438131934763429420…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024051`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `911` → 91 = Full contactless magnetic stripe read ❌<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T744021258A767024775343393829C976922` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** A check cannot be read contactlessly.<br><br>**Corrected version.** Table 005 = `901` (MICR) or `011` (keyed).

</td>
</tr>

<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**4 TCs**<br>TC-002473<br>TC-002484<br>TC-002495<br>TC-002506<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Network Token response expected for a check)<br><br>🆕 **New in 08-12**

</td>
<td align="left" valign="top">

**"Authorization Only (Network Token Data Response returned) → approved" is generated for checks.** Network Token Data (Segments 153/154) carries card-network token data; a check has no network token, and the base transaction (Authorization Only) is not supported for checks (§10.8.2, p.132).<br><br>**4 TCs**.<br><br>**Prior run (02-12):** 0 - new.<br><br>**Fix:** remove.

</td>
<td align="left" valign="top">

**Test case:** **TC-002473** (BR1_TS5_TC9)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only (Network Token Data Response returned) → approved*<br><br>**File:** `TD-TC-002473.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002473.json, auth_only):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `041` (POS Authorization Only, Certegy (Formerly Telecredit) Check); **Account Number** = `872701971979550063965095` (24 digits); **Card Discretionary Block Data** = `530272312298384450439007511449…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024731`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T066873150A536903716522086480C527320` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Response check that cannot occur for this program.<br><br>**Corrected version.** Remove.

</td>
</tr>

<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**1 TC**<br>TC-002394<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Negative test expects approval)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**TC-002394 "Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved" is labelled Negative but expects approval** (producer audit `H-NEG-APPROVE`, *"expects 0"*).<br><br>**Prior run (02-12):** same TC pattern, not reported.<br><br>**Fix:** polarity Positive (it checks the response when Table 028 is not sent).

</td>
<td align="left" valign="top">

**Test case:** **TC-002394** (BR1_TS1_TC18)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved*<br><br>**File:** `TD-TC-002394.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002394.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `620449960574665582753227` (24 digits); **Card Discretionary Block Data** = `610377381588095540164375087949…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023941`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T977790086A310262605792930154C855170` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Polarity and expected result contradict each other.<br><br>**Corrected version.** Polarity Positive.

</td>
</tr>

<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002391<br>TC-002393<br>TC-002422<br>TC-002424<br>TC-002442<br>TC-002444<br>TC-002462<br>TC-002464<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for check transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-002391** (BR1_TS1_TC16)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-002391.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002391.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `620449960574665582753227` (24 digits); **Card Discretionary Block Data** = `610377381588095540164375087949…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023911`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `65256767301551099955265113463`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T977790086A310262605792930154C855170` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**5 TCs**<br>TC-002398 to TC-002402 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**5 TCs**: TC-002398, TC-002399, TC-002400, TC-002401, TC-002402.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-002398** (BR1_TS1_TC22)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002398.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002398.json, void_return):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `U` + `041` (Void of a Merchandise Return, Certegy (Formerly Telecredit) Check); **Account Number** = `185261008162576940196315` (24 digits); **Card Discretionary Block Data** = `684963199048654819971998284237…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023981`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `112`.** **MICR Data** = `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR5 - InComm Stored Value (S.No 28-32)

Folder `11_br\incomm_stored_value` · 238 TCs · 390 test-data files · build `incomm_stored_value-63ae07a464`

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

28

</td>
<td align="left" valign="top">

**52 TCs**<br>TC-002948 to TC-002949 (2 TCs)<br>TC-002961 to TC-002962 (2 TCs)<br>TC-002974 to TC-002975 (2 TCs)<br>TC-002987 to TC-002988 (2 TCs)<br>TC-003007 to TC-003009 (3 TCs)<br>TC-003035 to TC-003037 (3 TCs)<br>TC-003059 to TC-003061 (3 TCs)<br>TC-003083 to TC-003085 (3 TCs)<br>TC-003094<br>TC-003097<br>TC-003100<br>TC-003103<br>TC-003106<br>TC-003109<br>TC-003112<br>TC-003115<br>TC-003118<br>TC-003121<br>… + 22 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 52 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **SV2 (SV1/SV3/SV4 by transaction)**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 48 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-002948** (BR1_TS1_TC11)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-002948.step1.purchase.json`, `TD-TC-002948.step2.reversal.json`, `TD-TC-002948.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002948.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `7157` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (SV2 (SV1/SV3/SV4 by transaction)), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**238 TCs**<br>TC-002938 to TC-002949 (12 TCs)<br>TC-002951 to TC-002962 (12 TCs)<br>TC-002964 to TC-002975 (12 TCs)<br>TC-002977 to TC-002988 (12 TCs)<br>TC-002990<br>TC-002992 to TC-002998 (7 TCs)<br>TC-003000 to TC-003011 (12 TCs)<br>TC-003013 to TC-003014 (2 TCs)<br>TC-003016 to TC-003021 (6 TCs)<br>TC-003023 to TC-003028 (6 TCs)<br>TC-003030 to TC-003039 (10 TCs)<br>TC-003041 to TC-003042 (2 TCs)<br>TC-003044 to TC-003045 (2 TCs)<br>TC-003047 to TC-003052 (6 TCs)<br>TC-003054 to TC-003063 (10 TCs)<br>TC-003065 to TC-003066 (2 TCs)<br>TC-003068 to TC-003069 (2 TCs)<br>TC-003071 to TC-003076 (6 TCs)<br>… + 116 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **119 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br>• **238 TCs**: stored-value Account Number is 24 digits. **Element 2** (p.364): *"Stored Value cards: The length of the Account Number should be 16 or 19 bytes."*<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-002938** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002938.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002938.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)); **Account Number** = `469628189228483781220135` (24 digits) ❌; **Card Discretionary Block Data** = `286478496591404019308216411277…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `029381`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-003017 to TC-003018 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.7.3 (p.128) lists the supported transactions; it does not include `6` Mail/Phone Purchase, `B` Mail/Phone Authorization Only.<br><br>**2 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 2 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-003017** (BR1_TS5_TC24)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-003017.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-003017.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `078` (Mail/Phone Purchase, Phone (stored value)); **Account Number** = `908477121577531556968597` (24 digits); **Card Discretionary Block Data** = `550076339647079551770844829404…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `030171`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-003014<br>TC-003016<br>TC-003042<br>TC-003044<br>TC-003066<br>TC-003068<br>TC-003090<br>TC-003092<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for stored-value transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*. **Stored-value exception:** §10.7.5 Postal Code Capture (p.130-131) lets the device send the ZIP Code in Table 003, but *"The value of the ZIP Code™ is not validated by the issuer and does not have any bearing on the approval or decline of a transaction. The ZIP Code™ is used for reporting purposes only."* - so sending Table 003 is valid, while expecting *"AVS or NVS or Both Information returned"* is not; the CVV variants remain not applicable.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-003014** (BR1_TS5_TC22)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-003014.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-003014.json, auth_only):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `078` (POS Authorization Only, Phone (stored value)); **Account Number** = `308249284596765164203967` (24 digits); **Card Discretionary Block Data** = `296697025926729518229014882899…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `030141`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `07376225703170702276492069476`<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-003019 to TC-003020 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**2 TCs**: TC-003019, TC-003020.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-003019** (BR1_TS5_TC26)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-003019.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-003019.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `U` + `078` (Void of a Merchandise Return, Phone (stored value)); **Account Number** = `396192332811887880490287` (24 digits); **Card Discretionary Block Data** = `607762629142833974711127691935…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `030191`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR6 - ESI Loyalty (Canada) Stored Value (S.No 33-38)

Folder `11_br\esi_loyalty_canada_stored_value` · 231 TCs · 379 test-data files · build `esi_loyalty_canada_stored_value-66f7aeac6c`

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

33

</td>
<td align="left" valign="top">

**48 TCs**<br>TC-002665 to TC-002666 (2 TCs)<br>TC-002678 to TC-002679 (2 TCs)<br>TC-002691 to TC-002692 (2 TCs)<br>TC-002704 to TC-002705 (2 TCs)<br>TC-002724 to TC-002726 (3 TCs)<br>TC-002753 to TC-002755 (3 TCs)<br>TC-002777 to TC-002779 (3 TCs)<br>TC-002801 to TC-002803 (3 TCs)<br>TC-002812<br>TC-002815<br>TC-002818<br>TC-002821<br>TC-002824<br>TC-002827<br>TC-002830<br>TC-002833<br>TC-002836<br>TC-002839<br>… + 18 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 48 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **SV2 (SV1/SV3/SV4 by transaction)**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 48 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-002665** (BR1_TS1_TC11)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-002665.step1.purchase.json`, `TD-TC-002665.step2.reversal.json`, `TD-TC-002665.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002665.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `9449` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (SV2 (SV1/SV3/SV4 by transaction)), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**231 TCs**<br>TC-002655 to TC-002666 (12 TCs)<br>TC-002668 to TC-002679 (12 TCs)<br>TC-002681 to TC-002692 (12 TCs)<br>TC-002694 to TC-002705 (12 TCs)<br>TC-002707<br>TC-002709 to TC-002715 (7 TCs)<br>TC-002717 to TC-002728 (12 TCs)<br>TC-002730 to TC-002731 (2 TCs)<br>TC-002733 to TC-002739 (7 TCs)<br>TC-002741 to TC-002746 (6 TCs)<br>TC-002748 to TC-002757 (10 TCs)<br>TC-002759 to TC-002760 (2 TCs)<br>TC-002762 to TC-002763 (2 TCs)<br>TC-002765 to TC-002770 (6 TCs)<br>TC-002772 to TC-002781 (10 TCs)<br>TC-002783 to TC-002784 (2 TCs)<br>TC-002786 to TC-002787 (2 TCs)<br>TC-002789 to TC-002794 (6 TCs)<br>… + 108 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **116 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br>• **231 TCs**: stored-value Account Number is 24 digits. **Element 2** (p.364): *"Stored Value cards: The length of the Account Number should be 16 or 19 bytes."*<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-002655** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002655.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002655.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)); **Account Number** = `728497614040215421241406` (24 digits) ❌; **Card Discretionary Block Data** = `039021526243764923924945078158…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `026551`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**177 TCs**<br>TC-002655<br>TC-002660 to TC-002661 (2 TCs)<br>TC-002664 to TC-002666 (3 TCs)<br>TC-002668<br>TC-002673 to TC-002674 (2 TCs)<br>TC-002677 to TC-002679 (3 TCs)<br>TC-002681<br>TC-002686 to TC-002687 (2 TCs)<br>TC-002690 to TC-002692 (3 TCs)<br>TC-002694<br>TC-002699 to TC-002700 (2 TCs)<br>TC-002703 to TC-002705 (3 TCs)<br>TC-002707<br>TC-002709 to TC-002710 (2 TCs)<br>TC-002715<br>TC-002717<br>TC-002719 to TC-002722 (4 TCs)<br>TC-002724 to TC-002727 (4 TCs)<br>… + 140 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Wrong Card Type in Prompt Code)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Prompt Code Card Type `078` is used; this card needs `079`.**<br><br>Appendix C (p.511) types InComm and Safeway as *"Stored value/Phone/Gift"* but authorizer 24 *"ESI Loyalty (Canada)"* as *"Stored Value"* only, and Appendix E (p.519/522) gives `078` = *Phone* stored value and `079` = *Stored value*. Appendix C does not map authorizers to prompt codes, so the SME should confirm `079` (as in the 02-12 report).<br><br>**177 positive TCs** (and every other financial leg of this BR) send Card Type `078`.<br><br>**Prior run (02-12):** same defect, 415 TCs.<br><br>**Fix:** Prompt Code card type `079`.

</td>
<td align="left" valign="top">

**Test case:** **TC-002655** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002655.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002655.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ❌; **Account Number** = `728497614040215421241406` (24 digits); **Card Discretionary Block Data** = `039021526243764923924945078158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `026551`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Card Type `078` belongs to another card program.<br><br>**Corrected version.** Prompt Code = transaction type + `079`.

</td>
</tr>

<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-002734 to TC-002735 (2 TCs)<br>TC-002738<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.7.3 (p.128) lists the supported transactions; it does not include `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only.<br><br>**3 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 3 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-002734** (BR1_TS5_TC24)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002734.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002734.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `078` (Mail/Phone Purchase, Phone (stored value)); **Account Number** = `894201850040299518951508` (24 digits); **Card Discretionary Block Data** = `100091111663552393068358036928…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `027341`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002731<br>TC-002733<br>TC-002760<br>TC-002762<br>TC-002784<br>TC-002786<br>TC-002808<br>TC-002810<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for stored-value transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*. **Stored-value exception:** §10.7.5 Postal Code Capture (p.130-131) lets the device send the ZIP Code in Table 003, but *"The value of the ZIP Code™ is not validated by the issuer and does not have any bearing on the approval or decline of a transaction. The ZIP Code™ is used for reporting purposes only."* - so sending Table 003 is valid, while expecting *"AVS or NVS or Both Information returned"* is not; the CVV variants remain not applicable.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-002731** (BR1_TS5_TC22)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-002731.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002731.json, auth_only):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `078` (POS Authorization Only, Phone (stored value)); **Account Number** = `842861184153539105801269` (24 digits); **Card Discretionary Block Data** = `837891126666688151148341082706…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `027311`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `92881230722186448400161823535`<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-002736 to TC-002737 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**2 TCs**: TC-002736, TC-002737.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-002736** (BR1_TS5_TC26)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002736.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002736.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `U` + `078` (Void of a Merchandise Return, Phone (stored value)); **Account Number** = `689663136515225839118204` (24 digits); **Card Discretionary Block Data** = `626149575267921730932978798740…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `027361`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR7 - First Data Loyalty Solutions Loyalty (S.No 39-45)

Folder `11_br\fdls_loyalty` · 92 TCs · 152 test-data files · build `fdls_loyalty-78f67dbfe7`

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

39

</td>
<td align="left" valign="top">

**12 TCs**<br>TC-002550 to TC-002551 (2 TCs)<br>TC-002579 to TC-002580 (2 TCs)<br>TC-002601 to TC-002602 (2 TCs)<br>TC-002623 to TC-002624 (2 TCs)<br>TC-002632<br>TC-002635<br>TC-002638<br>TC-002641<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 12 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **the payment card's bucket (loyalty is not a totals bucket)**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-002550** (BR1_TS1_TC12)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-002550.step1.purchase.json`, `TD-TC-002550.step2.reversal.json`, `TD-TC-002550.step3.totals.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002550.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `0571` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (the payment card's bucket (loyalty is not a totals bucket)), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**70 TCs**<br>TC-002533<br>TC-002537 to TC-002540 (4 TCs)<br>TC-002543<br>TC-002545 to TC-002552 (8 TCs)<br>TC-002554 to TC-002555 (2 TCs)<br>TC-002557 to TC-002561 (5 TCs)<br>TC-002563 to TC-002565 (3 TCs)<br>TC-002569 to TC-002572 (4 TCs)<br>TC-002574 to TC-002581 (8 TCs)<br>TC-002583 to TC-002584 (2 TCs)<br>TC-002586<br>TC-002609<br>TC-002613 to TC-002616 (4 TCs)<br>TC-002618 to TC-002625 (8 TCs)<br>TC-002627 to TC-002628 (2 TCs)<br>TC-002630 to TC-002632 (3 TCs)<br>TC-002634 to TC-002635 (2 TCs)<br>TC-002640 to TC-002641 (2 TCs)<br>… + 9 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **70 TCs** (swiped / contactless loyalty variants): Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."* (The Loyalty request has no Table 005, so the entry mode is taken from the TC name.)<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-002533** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002533.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002533.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `335255275063877514803369` (24 digits) ❌; **Card Discretionary Block Data** = `163724569743552008740321616158…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025331`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `952249`; Points to Redeem `280778`; Coupon ID `1953227481757723232`; Coupon Amount `94214483` ($942,144.83); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**21 TCs**<br>TC-002587<br>TC-002591 to TC-002594 (4 TCs)<br>TC-002596 to TC-002603 (8 TCs)<br>TC-002605 to TC-002606 (2 TCs)<br>TC-002608<br>TC-002637 to TC-002638 (2 TCs)<br>TC-002645<br>TC-002649<br>TC-002653<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Keyed loyalty test sends track data)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**"Manual / Keyed" loyalty tests send 51 characters of card data instead of the keyed expiry.**<br><br>**§10.9.1.2 Manual Entry** (p.135): *"the device should prompt for manual entry of the Account Number and Expiration Date (MMYY) … When no expiration data is present, the device sends a default value of 1249 (MMYY)."*<br><br>**21 TCs**.<br><br>**Prior run (02-12):** 0 (keyed loyalty legs sent MMYY).<br><br>**Fix:** CDBD = `MMYY` (or `1249`).

</td>
<td align="left" valign="top">

**Test case:** **TC-002587** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved*<br><br>**File:** `TD-TC-002587.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002587.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `691834014488643659642942` (24 digits); **Card Discretionary Block Data** = `810060998729923334774649889379…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025871`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `358460`; Points to Redeem `418667`; Coupon ID `5866559742765021728`; Coupon Amount `73619294` ($736,192.94); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** Keyed transaction carrying swiped-style data.<br><br>**Corrected version.** CDBD = `1249`.

</td>
</tr>

<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**7 TCs**<br>TC-002558 to TC-002564 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.9.2/§10.9.3 (p.135-136) lists the supported transactions; it does not include `3` POS Authorization Only, `6` Mail/Phone Purchase, `7` Merchandise return, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation.<br><br>**7 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 6 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-002558** (BR1_TS1_TC18)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002558.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002558.json, moto_purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `040` (Mail/Phone Purchase, Loyalty); **Account Number** = `043775624892866202964754` (24 digits); **Card Discretionary Block Data** = `328200666803963825708197020210…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025581`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `952249`; Points to Redeem `280778`; Coupon ID `1953227481757723232`; Coupon Amount `94214483` ($942,144.83); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002555<br>TC-002557<br>TC-002584<br>TC-002586<br>TC-002606<br>TC-002608<br>TC-002628<br>TC-002630<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for loyalty transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*. In the Loyalty Card Transaction Request the tables cannot even be sent - it has no Segment 111 (§11.2.1, p.174-175); the producer's own release check flags these TCs `CONF_G3_TABLE_MISSING`.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-002555** (BR1_TS1_TC16)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-002555.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002555.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `335255275063877514803369` (24 digits); **Card Discretionary Block Data** = `163724569743552008740321616158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025551`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `952249`; Points to Redeem `280778`; Coupon ID `1953227481757723232`; Coupon Amount `94214483` ($942,144.83); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

**84 TCs**<br>TC-002533<br>TC-002537 to TC-002540 (4 TCs)<br>TC-002545 to TC-002552 (8 TCs)<br>TC-002554 to TC-002555 (2 TCs)<br>TC-002557<br>TC-002565<br>TC-002569 to TC-002572 (4 TCs)<br>TC-002574 to TC-002581 (8 TCs)<br>TC-002583 to TC-002584 (2 TCs)<br>TC-002586 to TC-002587 (2 TCs)<br>TC-002591 to TC-002594 (4 TCs)<br>TC-002596 to TC-002603 (8 TCs)<br>TC-002605 to TC-002606 (2 TCs)<br>TC-002608 to TC-002609 (2 TCs)<br>TC-002613 to TC-002616 (4 TCs)<br>TC-002618 to TC-002625 (8 TCs)<br>TC-002627 to TC-002628 (2 TCs)<br>TC-002630 to TC-002632 (3 TCs)<br>… + 18 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Entry-mode variants are duplicates)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**The four entry-mode variants (Magnetic Stripe / Manual / Contactless MSR / Contactless Mobile) produce the same message.**<br><br>The **Loyalty Card Transaction Request** (§11.2.1, p.174-175) carries only Segments 100, 108 and 114 - there is no Segment 111, so Table 005 (POS Entry Mode) cannot be sent. The producer itself rejects all 92 TCs: *"RULE_CHECK_UNEVALUABLE: LEG-ENTRY-MODE … could not be read"* and *"SCENARIO_PARAMETER_NOT_PLACED"*.<br><br>**84 TCs** are structurally identical to their siblings (only random values differ).<br><br>**Prior run (02-12):** 72 TCs, not reported.<br><br>**Fix:** one TC per distinct message (keep swipe and keyed only, with keyed = MMYY).

</td>
<td align="left" valign="top">

**Test case:** **TC-002533** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002533.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002533.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `335255275063877514803369` (24 digits); **Card Discretionary Block Data** = `163724569743552008740321616158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025331`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `952249`; Points to Redeem `280778`; Coupon ID `1953227481757723232`; Coupon Amount `94214483` ($942,144.83); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** Entry mode is part of the TC name but not of the message.<br><br>**Corrected version.** Collapse the variants.

</td>
</tr>

<tr>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

**1 TC**<br>TC-002562<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**1 TC**: TC-002562.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-002562** (BR1_TS1_TC22)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002562.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002562.json, cancellation):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `S` + `040` (Cancellation, Loyalty); **Account Number** = `727591546882781643557174` (24 digits); **Card Discretionary Block Data** = `511086153746548804427181420163…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025621`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `952249`; Points to Redeem `280778`; Coupon ID `1953227481757723232`; Coupon Amount `94214483` ($942,144.83); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR8 - A Toda Hora Banco Popular EBT (S.No 46-53)

Folder `11_br\atoda_ebt` · 149 TCs · 241 test-data files · build `atoda_ebt-244d172a4a`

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

46

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-001861 to TC-001862 (2 TCs)<br>TC-001890 to TC-001891 (2 TCs)<br>TC-001913 to TC-001914 (2 TCs)<br>TC-001936 to TC-001937 (2 TCs)<br>TC-001949 to TC-001950 (2 TCs)<br>TC-001957 to TC-001958 (2 TCs)<br>TC-001965 to TC-001966 (2 TCs)<br>TC-001973 to TC-001974 (2 TCs)<br>TC-001977<br>TC-001980<br>TC-001983<br>TC-001986<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 20 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **EF**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-001861** (BR1_TS1_TC17)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-001861.step1.purchase.json`, `TD-TC-001861.step2.reversal.json`, `TD-TC-001861.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001861.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `4980` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (EF), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

47

</td>
<td align="left" valign="top">

**77 TCs**<br>TC-001843<br>TC-001845 to TC-001851 (7 TCs)<br>TC-001853 to TC-001863 (11 TCs)<br>TC-001865 to TC-001866 (2 TCs)<br>TC-001868 to TC-001871 (4 TCs)<br>TC-001874 to TC-001875 (2 TCs)<br>TC-001877 to TC-001882 (6 TCs)<br>TC-001884 to TC-001892 (9 TCs)<br>TC-001894 to TC-001895 (2 TCs)<br>TC-001897<br>TC-001944 to TC-001950 (7 TCs)<br>TC-001952 to TC-001958 (7 TCs)<br>TC-001976 to TC-001977 (2 TCs)<br>TC-001979 to TC-001980 (2 TCs)<br>TC-001988 to TC-001989 (2 TCs)<br>TC-001992 to TC-001995 (4 TCs)<br>TC-002000 to TC-002001 (2 TCs)<br>TC-002004 to TC-002005 (2 TCs)<br>… + 4 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **77 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-001843** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-001843.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001843.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `100570931205577685374251` (24 digits) ❌; **Card Discretionary Block Data** = `134296529904375557811046321830…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018431`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

48

</td>
<td align="left" valign="top">

**131 TCs**<br>TC-001843<br>TC-001845 to TC-001851 (7 TCs)<br>TC-001854 to TC-001862 (9 TCs)<br>TC-001865 to TC-001866 (2 TCs)<br>TC-001868<br>TC-001875<br>TC-001877 to TC-001882 (6 TCs)<br>TC-001885 to TC-001891 (7 TCs)<br>TC-001894 to TC-001895 (2 TCs)<br>TC-001897 to TC-001898 (2 TCs)<br>TC-001900 to TC-001905 (6 TCs)<br>TC-001908 to TC-001914 (7 TCs)<br>TC-001917 to TC-001918 (2 TCs)<br>TC-001920 to TC-001921 (2 TCs)<br>TC-001923 to TC-001928 (6 TCs)<br>TC-001931 to TC-001937 (7 TCs)<br>TC-001940 to TC-001941 (2 TCs)<br>TC-001943 to TC-001950 (8 TCs)<br>… + 53 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PIN block missing)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**EBT originals are sent without an Encrypted PIN Block.**<br><br>§10.5.1.2 PIN Entry (p.112): *"All transactions—except the Food Stamp Electronic Voucher transaction, Food Stamp Reversal (Void) transaction, and Cash Benefit Reversal (Void) transaction—require PIN entry."*; §10.5.1.3: *"the store's device must prompt for the PIN regardless of Account Number entry mode"*.<br><br>**131 of 149 TCs** send purchases / returns / authorizations / balance inquiries with `EncryptedPINBlockData` empty (the inline request marks it `omitted` - *CONDITIONAL_FIELD_OMITTED*). Only the "… on a POS terminal with online pin" variants carry a PIN block. The delivery contract says an awaited PIN block is sent as a provisional value - never an empty field.<br><br>**Effect:** the host must decline these as PIN-required; positives cannot be approved.<br><br>**Prior run (02-12):** 0 such findings (PIN blocks were sent as hex stand-ins).<br><br>**Fix:** send a provisional KSN + PIN block on every PIN-required leg and list it under `awaiting_client_value`.

</td>
<td align="left" valign="top">

**Test case:** **TC-001843** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-001843.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001843.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `100570931205577685374251` (24 digits); **Card Discretionary Block Data** = `134296529904375557811046321830…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018431`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required transaction.<br><br>**Corrected version.** Encrypted PIN Block = KSN (16-20 hex) + 16-hex PIN block (provisional until the client test PIN is supplied).

</td>
</tr>

<tr>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-001853<br>TC-001884<br>TC-001907<br>TC-001930<br>TC-001993<br>TC-001995<br>TC-001997<br>TC-001999<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EBT Data Segment misused)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**"Purchase/Capture with optional EBT Data Segment" sends eWIC-only data and a voucher number on an ordinary SNAP purchase.**<br><br>**§12.4 EBT Data Segment** (p.232-233): Voucher ID *"Identifies the preprinted EBT voucher used in a local Approval transaction"*; WIC Discount Amount *"Identifies discounts/cents-off coupon amounts unique to eWIC transactions"*; WIC Product Data *"Identifies data unique to eWIC transactions"*. **§10.5.2** (p.114): electronic vouchers *"electronically submit food stamp approvals received over the phone"* (with the phone Approval Number).<br><br>**8 TCs** (Card Type `073`, non-eWIC authorizer) send a Voucher ID, a 40-character WIC Discount Amount and ~3,000 random characters of WIC Product Data (Segment 103 Length `3066`), without a PIN block or an Approval Number.<br><br>**Prior run (02-12):** same 8 TCs, not reported.<br><br>**Fix:** for the optional segment send only fields that apply to a SNAP purchase (e.g. Clerk ID); test the electronic voucher as its own transaction with the phone Approval Number.

</td>
<td align="left" valign="top">

**Test case:** **TC-001853** (BR1_TS1_TC9)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br><br>**File:** `TD-TC-001853.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001853.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 103, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `694603198670751648153926` (24 digits); **Card Discretionary Block Data** = `270227365218141491820325741020…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018531`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 103 (EBT Data), Length `3066`.** Voucher ID `7897581274`; WIC Discount Amount `000000000000…` (40 chars); WIC Product Data `JUOI3R8EAEP2M0XC…` (3001 chars) ❌.<br><br>**What is wrong.** eWIC fields and a voucher number on a normal food-stamp purchase.<br><br>**Corrected version.** Segment 103 with Clerk ID only (or omit it); voucher clear tested separately.

</td>
</tr>

<tr>
<td align="left" valign="top">

50

</td>
<td align="left" valign="top">

**5 TCs**<br>TC-001869 to TC-001871 (3 TCs)<br>TC-001873 to TC-001874 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.5.3 (p.114) lists the supported transactions; it does not include `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation.<br><br>**5 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 5 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-001869** (BR1_TS1_TC23)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-001869.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001869.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `073` (Mail/Phone Purchase, EBT food stamps); **Account Number** = `788766737248009691977079` (24 digits); **Card Discretionary Block Data** = `389521996674566151231457778305…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018691`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-001866<br>TC-001868<br>TC-001895<br>TC-001897<br>TC-001918<br>TC-001920<br>TC-001941<br>TC-001943<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for EBT transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-001866** (BR1_TS1_TC21)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-001866.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001866.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `100570931205577685374251` (24 digits); **Card Discretionary Block Data** = `134296529904375557811046321830…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018661`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `04251231505044448967991852734`<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

52

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-001945 to TC-001949 (5 TCs)<br>TC-001953 to TC-001957 (5 TCs)<br>TC-001961 to TC-001965 (5 TCs)<br>TC-001969 to TC-001973 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**24 void legs in 20 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason.<br><br>**Prior run (02-12):** present (41 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

**Test case:** **TC-001947** (BR1_TS5_TC4)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-001947.step1.return.json`, `TD-TC-001947.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001947.step1.return.json, return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `7` + `073` (Merchandise return, EBT food stamps); **Account Number** = `693518396010290085880470` (24 digits); **Card Discretionary Block Data** = `301044163068630680166948901158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `019471`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**Step 2 (TD-TC-001947.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `133`.** **Prompt Code** = `U` + `073` (Void of a Merchandise Return, EBT food stamps); **Account Number** = `693518396010290085880470` (24 digits); **Card Discretionary Block Data** = `301044163068630680166948901158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `019471`; **Approval Number** = `0GT6CR`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-001872 to TC-001873 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**2 TCs**: TC-001872, TC-001873.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-001872** (BR1_TS1_TC26)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-001872.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001872.json, moto_reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `C` + `073` (Mail/Phone Reversal, EBT food stamps); **Account Number** = `587152188705491225192084` (24 digits); **Card Discretionary Block Data** = `838799754971048161002579379823…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018721`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR9 - Maestro Direct Debit (S.No 54-61)

Folder `11_br\maestro_debit` · 345 TCs · 603 test-data files · build `maestro_debit-37dff4b3fd`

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

54

</td>
<td align="left" valign="top">

**123 TCs**<br>TC-000001<br>TC-000003 to TC-000023 (21 TCs)<br>TC-000026 to TC-000027 (2 TCs)<br>TC-000029 to TC-000031 (3 TCs)<br>TC-000033 to TC-000034 (2 TCs)<br>TC-000036 to TC-000053 (18 TCs)<br>TC-000056 to TC-000057 (2 TCs)<br>TC-000059<br>TC-000156 to TC-000170 (15 TCs)<br>TC-000172<br>TC-000174 to TC-000188 (15 TCs)<br>TC-000190<br>TC-000260 to TC-000266 (7 TCs)<br>TC-000269 to TC-000275 (7 TCs)<br>TC-000310 to TC-000311 (2 TCs)<br>TC-000314 to TC-000315 (2 TCs)<br>TC-000330 to TC-000331 (2 TCs)<br>TC-000336 to TC-000337 (2 TCs)<br>… + 19 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV chip data is a placeholder)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every EMV request carries a random 999-character placeholder instead of EMV chip data.**<br><br>**Element 190 EMV Chip Data** (p.478): *"EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included"*; the element is binary (*"All fields after the table length are in binary format"*).<br><br>**127 EMV legs in 123 TCs** send `EMVChipData` = 999 decimal digits (odd length, so not even binary/hex, no TLV, no AID), `EMVChipDataLength` = `999`, Segment 130 Length `2034` (`2035` in one negative), and `EMVAdditionalInformation` = 984 random letters/digits. The sidecar records the value as `awaiting_client_value` with replaceWith *"required spec input …\fact_resolution.json is missing or invalid"* - a generator build error, not a run-time expression the harness could substitute.<br><br>**Effect:** every EMV positive will be rejected at the chip-data layer and no EMV negative can isolate its target rule. The producer's release gate still reports `PLACEHOLDER_IN_MESSAGE = 0`.<br><br>**Prior run (02-12):** 0 such legs - chip data was BCD-length-prefixed TLV.<br><br>**Fix:** restore `fact_resolution.json` / the EMV profile in the build input, regenerate, and make `PLACEHOLDER_IN_MESSAGE` fail on any `awaiting_client_value` whose replaceWith is an error text.

</td>
<td align="left" valign="top">

**Test case:** **TC-000001** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-000001.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000001.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `371248789554378167851585` (24 digits); **Card Discretionary Block Data** = `914733602221481669147657955619…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000011`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `3549894327272156129203340811…` (999 characters) ❌; EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** EMV Chip Data is not EMV data (no TLV, no 9F06/84 AID, odd length); Chip Data Length and Segment 130 Length are derived from the placeholder.<br><br>**Corrected version.** BCD length prefix + TLV built from the EMV profile (e.g. 9F26, 9F27, 9F10, 9F37, 9F36, 95, 9A, 9C, 9F02, 5F2A, 82, 9F1A, 9F33, 9F34, 9F35, 84/9F06), Chip Data Length = binary byte count.

</td>
</tr>

<tr>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

**48 TCs**<br>TC-000020 to TC-000021 (2 TCs)<br>TC-000050 to TC-000051 (2 TCs)<br>TC-000076 to TC-000077 (2 TCs)<br>TC-000100 to TC-000101 (2 TCs)<br>TC-000124 to TC-000125 (2 TCs)<br>TC-000148 to TC-000149 (2 TCs)<br>TC-000168 to TC-000170 (3 TCs)<br>TC-000186 to TC-000188 (3 TCs)<br>TC-000204 to TC-000206 (3 TCs)<br>TC-000221 to TC-000223 (3 TCs)<br>TC-000238 to TC-000240 (3 TCs)<br>TC-000255 to TC-000257 (3 TCs)<br>TC-000265 to TC-000266 (2 TCs)<br>TC-000274 to TC-000275 (2 TCs)<br>TC-000283 to TC-000284 (2 TCs)<br>TC-000291 to TC-000292 (2 TCs)<br>TC-000299 to TC-000300 (2 TCs)<br>TC-000307 to TC-000308 (2 TCs)<br>… + 6 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 48 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **DB**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-000020** (BR1_TS1_TC20)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-000020.step1.purchase.json`, `TD-TC-000020.step2.reversal.json`, `TD-TC-000020.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000020.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `4787` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (DB), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

56

</td>
<td align="left" valign="top">

**238 TCs**<br>TC-000006 to TC-000009 (4 TCs)<br>TC-000013 to TC-000015 (3 TCs)<br>TC-000017 to TC-000020 (4 TCs)<br>TC-000032<br>TC-000039 to TC-000045 (7 TCs)<br>TC-000047 to TC-000050 (4 TCs)<br>TC-000060<br>TC-000062 to TC-000078 (17 TCs)<br>TC-000080 to TC-000081 (2 TCs)<br>TC-000083 to TC-000084 (2 TCs)<br>TC-000086 to TC-000102 (17 TCs)<br>TC-000104 to TC-000105 (2 TCs)<br>TC-000107 to TC-000108 (2 TCs)<br>TC-000110 to TC-000126 (17 TCs)<br>TC-000128 to TC-000129 (2 TCs)<br>TC-000131<br>TC-000137 to TC-000143 (7 TCs)<br>TC-000145 to TC-000148 (4 TCs)<br>… + 141 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **165 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br>• **145 TCs**: follow-on legs (reversal / completion / cancellation / TOR) repeat the 51-character provisional discretionary data instead of the 4-digit expiry. §10.2.5.2 (p.105): *"The host message should only contain … Account Number … Expiration Date (Field format: YYMM)"*.<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-000060** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-000060.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000060.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `309875503179525520981534` (24 digits) ❌; **Card Discretionary Block Data** = `948660408577442594774792140734…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000601`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

57

</td>
<td align="left" valign="top">

**334 TCs**<br>TC-000001<br>TC-000003 to TC-000021 (19 TCs)<br>TC-000023<br>TC-000026 to TC-000027 (2 TCs)<br>TC-000029<br>TC-000034<br>TC-000036 to TC-000051 (16 TCs)<br>TC-000053<br>TC-000056 to TC-000057 (2 TCs)<br>TC-000059 to TC-000060 (2 TCs)<br>TC-000062 to TC-000077 (16 TCs)<br>TC-000080 to TC-000081 (2 TCs)<br>TC-000083 to TC-000084 (2 TCs)<br>TC-000086 to TC-000101 (16 TCs)<br>TC-000104 to TC-000105 (2 TCs)<br>TC-000107 to TC-000108 (2 TCs)<br>TC-000110 to TC-000125 (16 TCs)<br>TC-000128 to TC-000129 (2 TCs)<br>… + 230 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PIN block missing)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**PIN-debit originals are sent without an Encrypted PIN Block.**<br><br>§10.2.1.3 PIN Entry (p.96): *"All transactions—except the Purchase Reversal transaction—require PIN entry."*.<br><br>**334 of 345 TCs** send purchases / returns / authorizations / balance inquiries with `EncryptedPINBlockData` empty (the inline request marks it `omitted` - *CONDITIONAL_FIELD_OMITTED*). Only the "… on a POS terminal with online pin" variants carry a PIN block. The delivery contract says an awaited PIN block is sent as a provisional value - never an empty field.<br><br>**Effect:** the host must decline these as PIN-required; positives cannot be approved.<br><br>**Prior run (02-12):** 0 such findings (PIN blocks were sent as hex stand-ins).<br><br>**Fix:** send a provisional KSN + PIN block on every PIN-required leg and list it under `awaiting_client_value`.

</td>
<td align="left" valign="top">

**Test case:** **TC-000001** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-000001.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000001.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `371248789554378167851585` (24 digits); **Card Discretionary Block Data** = `914733602221481669147657955619…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000011`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `3549894327272156129203340811…` (999 characters); EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required transaction.<br><br>**Corrected version.** Encrypted PIN Block = KSN (16-20 hex) + 16-hex PIN block (provisional until the client test PIN is supplied).

</td>
</tr>

<tr>
<td align="left" valign="top">

58

</td>
<td align="left" valign="top">

**3 TCs**<br>TC-000030 to TC-000031 (2 TCs)<br>TC-000033<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.2.2 (p.97) lists the supported transactions; it does not include `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only.<br><br>**3 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 3 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-000030** (BR1_TS1_TC27)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-000030.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000030.json, moto_purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `011` (Mail/Phone Purchase, Debit checking); **Account Number** = `192560558482866029045009` (24 digits); **Card Discretionary Block Data** = `687322096613180324829232523785…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000301`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0102100004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `1151332909696525058645898453…` (999 characters); EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

59

</td>
<td align="left" valign="top">

**12 TCs**<br>TC-000027<br>TC-000029<br>TC-000057<br>TC-000059<br>TC-000081<br>TC-000083<br>TC-000105<br>TC-000107<br>TC-000129<br>TC-000131<br>TC-000153<br>TC-000155<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for PIN-debit transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*.<br><br>**12 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 2 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-000027** (BR1_TS1_TC25)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-000027.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000027.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `371248789554378167851585` (24 digits); **Card Discretionary Block Data** = `914733602221481669147657955619…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000271`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `077`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>• Table `003` = `51805875646940832607492189256`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `3549894327272156129203340811…` (999 characters); EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

60

</td>
<td align="left" valign="top">

**30 TCs**<br>TC-000261 to TC-000265 (5 TCs)<br>TC-000270 to TC-000274 (5 TCs)<br>TC-000279 to TC-000283 (5 TCs)<br>TC-000287 to TC-000291 (5 TCs)<br>TC-000295 to TC-000299 (5 TCs)<br>TC-000303 to TC-000307 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**36 void legs in 30 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason.<br><br>**Prior run (02-12):** present (32 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

**Test case:** **TC-000263** (BR1_TS13_TC5)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-000263.step1.return.json`, `TD-TC-000263.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000263.step1.return.json, return):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `7` + `011` (Merchandise return, Debit checking); **Account Number** = `457272596328273752922445` (24 digits); **Card Discretionary Block Data** = `751032223124300614238147462174…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `002631`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0151962093349290209927853593…` (999 characters); EMV Additional Information = `N5UARTV12QPMBLGFQJDP…` (984 chars).<br><br>**Step 2 (TD-TC-000263.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `133`.** **Prompt Code** = `U` + `011` (Void of a Merchandise Return, Debit checking); **Account Number** = `457272596328273752922445` (24 digits); **Card Discretionary Block Data** = `751032223124300614238147462174…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `002631`; **Approval Number** = `U8E8YA`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

61

</td>
<td align="left" valign="top">

**1 TC**<br>TC-000032<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**1 TC**: TC-000032.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-000032** (BR1_TS1_TC29)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Reversal (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-000032.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000032.json, moto_reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `C` + `011` (Mail/Phone Reversal, Debit checking); **Account Number** = `137900941114622823096184` (24 digits); **Card Discretionary Block Data** = `647850845539690303836235378155…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000321`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR10 - Transactive EBT (Texas) EBT (S.No 62-69)

Folder `11_br\transactive_ebt` · 149 TCs · 241 test-data files · build `transactive_ebt-c18c36360b`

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

62

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-002037 to TC-002038 (2 TCs)<br>TC-002066 to TC-002067 (2 TCs)<br>TC-002089 to TC-002090 (2 TCs)<br>TC-002112 to TC-002113 (2 TCs)<br>TC-002125 to TC-002126 (2 TCs)<br>TC-002133 to TC-002134 (2 TCs)<br>TC-002141 to TC-002142 (2 TCs)<br>TC-002149 to TC-002150 (2 TCs)<br>TC-002153<br>TC-002156<br>TC-002159<br>TC-002162<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 20 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **EF**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-002037** (BR1_TS1_TC17)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-002037.step1.purchase.json`, `TD-TC-002037.step2.reversal.json`, `TD-TC-002037.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002037.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `2463` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (EF), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

63

</td>
<td align="left" valign="top">

**77 TCs**<br>TC-002019<br>TC-002021 to TC-002027 (7 TCs)<br>TC-002029 to TC-002039 (11 TCs)<br>TC-002041 to TC-002042 (2 TCs)<br>TC-002044 to TC-002047 (4 TCs)<br>TC-002050 to TC-002051 (2 TCs)<br>TC-002053 to TC-002058 (6 TCs)<br>TC-002060 to TC-002068 (9 TCs)<br>TC-002070 to TC-002071 (2 TCs)<br>TC-002073<br>TC-002120 to TC-002126 (7 TCs)<br>TC-002128 to TC-002134 (7 TCs)<br>TC-002152 to TC-002153 (2 TCs)<br>TC-002155 to TC-002156 (2 TCs)<br>TC-002164 to TC-002165 (2 TCs)<br>TC-002168 to TC-002171 (4 TCs)<br>TC-002176 to TC-002177 (2 TCs)<br>TC-002180 to TC-002181 (2 TCs)<br>… + 4 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **77 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-002019** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002019.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002019.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `689455698969304497172440` (24 digits) ❌; **Card Discretionary Block Data** = `799859786559809570618047493608…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `020191`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

64

</td>
<td align="left" valign="top">

**131 TCs**<br>TC-002019<br>TC-002021 to TC-002027 (7 TCs)<br>TC-002030 to TC-002038 (9 TCs)<br>TC-002041 to TC-002042 (2 TCs)<br>TC-002044<br>TC-002051<br>TC-002053 to TC-002058 (6 TCs)<br>TC-002061 to TC-002067 (7 TCs)<br>TC-002070 to TC-002071 (2 TCs)<br>TC-002073 to TC-002074 (2 TCs)<br>TC-002076 to TC-002081 (6 TCs)<br>TC-002084 to TC-002090 (7 TCs)<br>TC-002093 to TC-002094 (2 TCs)<br>TC-002096 to TC-002097 (2 TCs)<br>TC-002099 to TC-002104 (6 TCs)<br>TC-002107 to TC-002113 (7 TCs)<br>TC-002116 to TC-002117 (2 TCs)<br>TC-002119 to TC-002126 (8 TCs)<br>… + 53 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PIN block missing)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**EBT originals are sent without an Encrypted PIN Block.**<br><br>§10.5.1.2 PIN Entry (p.112): *"All transactions—except the Food Stamp Electronic Voucher transaction, Food Stamp Reversal (Void) transaction, and Cash Benefit Reversal (Void) transaction—require PIN entry."*; §10.5.1.3: *"the store's device must prompt for the PIN regardless of Account Number entry mode"*.<br><br>**131 of 149 TCs** send purchases / returns / authorizations / balance inquiries with `EncryptedPINBlockData` empty (the inline request marks it `omitted` - *CONDITIONAL_FIELD_OMITTED*). Only the "… on a POS terminal with online pin" variants carry a PIN block. The delivery contract says an awaited PIN block is sent as a provisional value - never an empty field.<br><br>**Effect:** the host must decline these as PIN-required; positives cannot be approved.<br><br>**Prior run (02-12):** 0 such findings (PIN blocks were sent as hex stand-ins).<br><br>**Fix:** send a provisional KSN + PIN block on every PIN-required leg and list it under `awaiting_client_value`.

</td>
<td align="left" valign="top">

**Test case:** **TC-002019** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002019.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002019.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `689455698969304497172440` (24 digits); **Card Discretionary Block Data** = `799859786559809570618047493608…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `020191`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required transaction.<br><br>**Corrected version.** Encrypted PIN Block = KSN (16-20 hex) + 16-hex PIN block (provisional until the client test PIN is supplied).

</td>
</tr>

<tr>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002029<br>TC-002060<br>TC-002083<br>TC-002106<br>TC-002169<br>TC-002171<br>TC-002173<br>TC-002175<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EBT Data Segment misused)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**"Purchase/Capture with optional EBT Data Segment" sends eWIC-only data and a voucher number on an ordinary SNAP purchase.**<br><br>**§12.4 EBT Data Segment** (p.232-233): Voucher ID *"Identifies the preprinted EBT voucher used in a local Approval transaction"*; WIC Discount Amount *"Identifies discounts/cents-off coupon amounts unique to eWIC transactions"*; WIC Product Data *"Identifies data unique to eWIC transactions"*. **§10.5.2** (p.114): electronic vouchers *"electronically submit food stamp approvals received over the phone"* (with the phone Approval Number).<br><br>**8 TCs** (Card Type `073`, non-eWIC authorizer) send a Voucher ID, a 40-character WIC Discount Amount and ~3,000 random characters of WIC Product Data (Segment 103 Length `3066`), without a PIN block or an Approval Number.<br><br>**Prior run (02-12):** same 8 TCs, not reported.<br><br>**Fix:** for the optional segment send only fields that apply to a SNAP purchase (e.g. Clerk ID); test the electronic voucher as its own transaction with the phone Approval Number.

</td>
<td align="left" valign="top">

**Test case:** **TC-002029** (BR1_TS1_TC9)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br><br>**File:** `TD-TC-002029.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002029.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 103, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `604667254776836977276414` (24 digits); **Card Discretionary Block Data** = `607467937390564637543860414176…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `020291`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 103 (EBT Data), Length `3066`.** Voucher ID `5675339701`; WIC Discount Amount `000000000000…` (40 chars); WIC Product Data `N73J4YF2OU4WS6KY…` (3001 chars) ❌.<br><br>**What is wrong.** eWIC fields and a voucher number on a normal food-stamp purchase.<br><br>**Corrected version.** Segment 103 with Clerk ID only (or omit it); voucher clear tested separately.

</td>
</tr>

<tr>
<td align="left" valign="top">

66

</td>
<td align="left" valign="top">

**5 TCs**<br>TC-002045 to TC-002047 (3 TCs)<br>TC-002049 to TC-002050 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.5.3 (p.114) lists the supported transactions; it does not include `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation.<br><br>**5 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 5 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-002045** (BR1_TS1_TC23)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002045.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002045.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `073` (Mail/Phone Purchase, EBT food stamps); **Account Number** = `378018114709234247315273` (24 digits); **Card Discretionary Block Data** = `465167261170678220074125511625…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `020451`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

67

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002042<br>TC-002044<br>TC-002071<br>TC-002073<br>TC-002094<br>TC-002096<br>TC-002117<br>TC-002119<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for EBT transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-002042** (BR1_TS1_TC21)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-002042.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002042.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `689455698969304497172440` (24 digits); **Card Discretionary Block Data** = `799859786559809570618047493608…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `020421`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `23536154493986687514094407565`<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

68

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-002121 to TC-002125 (5 TCs)<br>TC-002129 to TC-002133 (5 TCs)<br>TC-002137 to TC-002141 (5 TCs)<br>TC-002145 to TC-002149 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**24 void legs in 20 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason.<br><br>**Prior run (02-12):** present (41 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

**Test case:** **TC-002123** (BR1_TS5_TC4)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-002123.step1.return.json`, `TD-TC-002123.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002123.step1.return.json, return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `7` + `073` (Merchandise return, EBT food stamps); **Account Number** = `210261357805851522984682` (24 digits); **Card Discretionary Block Data** = `014933332238306804574858179207…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `021231`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**Step 2 (TD-TC-002123.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `133`.** **Prompt Code** = `U` + `073` (Void of a Merchandise Return, EBT food stamps); **Account Number** = `210261357805851522984682` (24 digits); **Card Discretionary Block Data** = `014933332238306804574858179207…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `021231`; **Approval Number** = `JEKOQC`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

69

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-002048 to TC-002049 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**2 TCs**: TC-002048, TC-002049.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-002048** (BR1_TS1_TC26)<br><br>**Name:** *BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002048.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002048.json, moto_reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `C` + `073` (Mail/Phone Reversal, EBT food stamps); **Account Number** = `569793751888401322918895` (24 digits); **Card Discretionary Block Data** = `876230061162370617321126416619…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `020481`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>


### BR11 - Deluxe EBT (S.No 70-77)

Folder `11_br\deluxe_ebt` · 149 TCs · 241 test-data files · build `deluxe_ebt-bb9d5b8a93`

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

70

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-002213 to TC-002214 (2 TCs)<br>TC-002242 to TC-002243 (2 TCs)<br>TC-002265 to TC-002266 (2 TCs)<br>TC-002288 to TC-002289 (2 TCs)<br>TC-002301 to TC-002302 (2 TCs)<br>TC-002309 to TC-002310 (2 TCs)<br>TC-002317 to TC-002318 (2 TCs)<br>TC-002325 to TC-002326 (2 TCs)<br>TC-002329<br>TC-002332<br>TC-002335<br>TC-002338<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 20 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*. Expected bucket for this BR: **EF**.<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** 0 TCs had a wrong label; all other labels were real codes - now every totals leg is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

**Test case:** **TC-002213** (BR1_TS1_TC17)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-002213.step1.purchase.json`, `TD-TC-002213.step2.reversal.json`, `TD-TC-002213.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002213.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `7639` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (EF), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

71

</td>
<td align="left" valign="top">

**77 TCs**<br>TC-002195<br>TC-002197 to TC-002203 (7 TCs)<br>TC-002205 to TC-002215 (11 TCs)<br>TC-002217 to TC-002218 (2 TCs)<br>TC-002220 to TC-002223 (4 TCs)<br>TC-002226 to TC-002227 (2 TCs)<br>TC-002229 to TC-002234 (6 TCs)<br>TC-002236 to TC-002244 (9 TCs)<br>TC-002246 to TC-002247 (2 TCs)<br>TC-002249<br>TC-002296 to TC-002302 (7 TCs)<br>TC-002304 to TC-002310 (7 TCs)<br>TC-002328 to TC-002329 (2 TCs)<br>TC-002331 to TC-002332 (2 TCs)<br>TC-002340 to TC-002341 (2 TCs)<br>TC-002344 to TC-002347 (4 TCs)<br>TC-002352 to TC-002353 (2 TCs)<br>TC-002356 to TC-002357 (2 TCs)<br>… + 4 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in:<br>• **77 TCs**: Account Number (24 digits) + `=` + Card Discretionary Block Data (51 characters) = 76 characters on swiped/contactless-MSR legs. **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12):** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

**Test case:** **TC-002195** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002195.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002195.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `965863133201713784960248` (24 digits) ❌; **Card Discretionary Block Data** = `176684998590161624863767038119…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `021951`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

72

</td>
<td align="left" valign="top">

**131 TCs**<br>TC-002195<br>TC-002197 to TC-002203 (7 TCs)<br>TC-002206 to TC-002214 (9 TCs)<br>TC-002217 to TC-002218 (2 TCs)<br>TC-002220<br>TC-002227<br>TC-002229 to TC-002234 (6 TCs)<br>TC-002237 to TC-002243 (7 TCs)<br>TC-002246 to TC-002247 (2 TCs)<br>TC-002249 to TC-002250 (2 TCs)<br>TC-002252 to TC-002257 (6 TCs)<br>TC-002260 to TC-002266 (7 TCs)<br>TC-002269 to TC-002270 (2 TCs)<br>TC-002272 to TC-002273 (2 TCs)<br>TC-002275 to TC-002280 (6 TCs)<br>TC-002283 to TC-002289 (7 TCs)<br>TC-002292 to TC-002293 (2 TCs)<br>TC-002295 to TC-002302 (8 TCs)<br>… + 53 more TCs (full list in `11Brs_AI_validation_defect_register.csv`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PIN block missing)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**EBT originals are sent without an Encrypted PIN Block.**<br><br>§10.5.1.2 PIN Entry (p.112): *"All transactions—except the Food Stamp Electronic Voucher transaction, Food Stamp Reversal (Void) transaction, and Cash Benefit Reversal (Void) transaction—require PIN entry."*; §10.5.1.3: *"the store's device must prompt for the PIN regardless of Account Number entry mode"*.<br><br>**131 of 149 TCs** send purchases / returns / authorizations / balance inquiries with `EncryptedPINBlockData` empty (the inline request marks it `omitted` - *CONDITIONAL_FIELD_OMITTED*). Only the "… on a POS terminal with online pin" variants carry a PIN block. The delivery contract says an awaited PIN block is sent as a provisional value - never an empty field.<br><br>**Effect:** the host must decline these as PIN-required; positives cannot be approved.<br><br>**Prior run (02-12):** 0 such findings (PIN blocks were sent as hex stand-ins).<br><br>**Fix:** send a provisional KSN + PIN block on every PIN-required leg and list it under `awaiting_client_value`.

</td>
<td align="left" valign="top">

**Test case:** **TC-002195** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002195.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002195.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `965863133201713784960248` (24 digits); **Card Discretionary Block Data** = `176684998590161624863767038119…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `021951`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required transaction.<br><br>**Corrected version.** Encrypted PIN Block = KSN (16-20 hex) + 16-hex PIN block (provisional until the client test PIN is supplied).

</td>
</tr>

<tr>
<td align="left" valign="top">

73

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002205<br>TC-002236<br>TC-002259<br>TC-002282<br>TC-002345<br>TC-002347<br>TC-002349<br>TC-002351<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EBT Data Segment misused)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**"Purchase/Capture with optional EBT Data Segment" sends eWIC-only data and a voucher number on an ordinary SNAP purchase.**<br><br>**§12.4 EBT Data Segment** (p.232-233): Voucher ID *"Identifies the preprinted EBT voucher used in a local Approval transaction"*; WIC Discount Amount *"Identifies discounts/cents-off coupon amounts unique to eWIC transactions"*; WIC Product Data *"Identifies data unique to eWIC transactions"*. **§10.5.2** (p.114): electronic vouchers *"electronically submit food stamp approvals received over the phone"* (with the phone Approval Number).<br><br>**8 TCs** (Card Type `073`, non-eWIC authorizer) send a Voucher ID, a 40-character WIC Discount Amount and ~3,000 random characters of WIC Product Data (Segment 103 Length `3066`), without a PIN block or an Approval Number.<br><br>**Prior run (02-12):** same 8 TCs, not reported.<br><br>**Fix:** for the optional segment send only fields that apply to a SNAP purchase (e.g. Clerk ID); test the electronic voucher as its own transaction with the phone Approval Number.

</td>
<td align="left" valign="top">

**Test case:** **TC-002205** (BR1_TS1_TC9)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br><br>**File:** `TD-TC-002205.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002205.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 103, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `644091683616195523776021` (24 digits); **Card Discretionary Block Data** = `364520041521354091939604379392…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `022051`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 103 (EBT Data), Length `3066`.** Voucher ID `5881604417`; WIC Discount Amount `000000000000…` (40 chars); WIC Product Data `74YIJG5BKVVABCSU…` (3001 chars) ❌.<br><br>**What is wrong.** eWIC fields and a voucher number on a normal food-stamp purchase.<br><br>**Corrected version.** Segment 103 with Clerk ID only (or omit it); voucher clear tested separately.

</td>
</tr>

<tr>
<td align="left" valign="top">

74

</td>
<td align="left" valign="top">

**5 TCs**<br>TC-002221 to TC-002223 (3 TCs)<br>TC-002225 to TC-002226 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>§10.5.3 (p.114) lists the supported transactions; it does not include `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation.<br><br>**5 TCs** are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):** 5 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-002221** (BR1_TS1_TC23)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002221.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002221.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `073` (Mail/Phone Purchase, EBT food stamps); **Account Number** = `009633708662485827254070` (24 digits); **Card Discretionary Block Data** = `281778583371512903415779229483…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `022211`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

75

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-002218<br>TC-002220<br>TC-002247<br>TC-002249<br>TC-002270<br>TC-002272<br>TC-002293<br>TC-002295<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification and card-verification option tests are generated for EBT transactions.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*.<br><br>**8 TCs** ("… sending avs = true …", "… with CVV Information (match), result returned → approved").<br><br>**Prior run (02-12):** 3 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

**Test case:** **TC-002218** (BR1_TS1_TC21)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-002218.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002218.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `965863133201713784960248` (24 digits); **Card Discretionary Block Data** = `176684998590161624863767038119…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `022181`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `00306327249938829837210341176`<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

76

</td>
<td align="left" valign="top">

**20 TCs**<br>TC-002297 to TC-002301 (5 TCs)<br>TC-002305 to TC-002309 (5 TCs)<br>TC-002313 to TC-002317 (5 TCs)<br>TC-002321 to TC-002325 (5 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**24 void legs in 20 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason.<br><br>**Prior run (02-12):** present (41 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

**Test case:** **TC-002299** (BR1_TS5_TC4)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-002299.step1.return.json`, `TD-TC-002299.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002299.step1.return.json, return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `7` + `073` (Merchandise return, EBT food stamps); **Account Number** = `672761374706129309549137` (24 digits); **Card Discretionary Block Data** = `792267050123334388139155985812…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `022991`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**Step 2 (TD-TC-002299.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `133`.** **Prompt Code** = `U` + `073` (Void of a Merchandise Return, EBT food stamps); **Account Number** = `672761374706129309549137` (24 digits); **Card Discretionary Block Data** = `792267050123334388139155985812…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `022991`; **Approval Number** = `DD4C9N`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

77

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-002224 to TC-002225 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**2 TCs**: TC-002224, TC-002225.<br><br>**Prior run (02-12):** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

**Test case:** **TC-002224** (BR1_TS1_TC26)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Reversal (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002224.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002224.json, moto_reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `C` + `073` (Mail/Phone Reversal, EBT food stamps); **Account Number** = `128094509445228544883050` (24 digits); **Card Discretionary Block Data** = `448404669663326277931729356409…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `022241`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

</tbody>
</table>
