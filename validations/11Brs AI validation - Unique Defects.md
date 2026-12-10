# 11Brs AI validation - Unique Defects

AI Dev run of **08-12-2026** - 11 BRs (`C:\Users\F5QGZOJ\Downloads\11_br`), **2,801 test cases**, **4,595 test-data files**, validated against **BUYPASS ATL105 2026-5** (MasterCard Fleet also against the Petroleum Industry Processing Specifications 2025-1). This document lists only test-data and test-design defects, **each defect once**: when the same defect appears in several BRs, its row names those BRs and gives each BR's own counts; coverage gaps, open items and execution-readiness items are in the full report (`AI_DEV_RUN_08-12-2026_11BR_DETAILED_VALIDATION_DEFECT_REPORT.md`). BRs are numbered BR1-BR11 in this document.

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

| BR | Network / program | Folder | TCs | Test-data files | Positive / Negative | Scenarios with TCs | TC status | Producer verification | Ready to run | TCs with a defect | Unique defects that apply (S.No) |
| --- | --- | --- | ---: | ---: | --- | --- | --- | --- | --- | ---: | --- |
| BR1 | MasterCard Credit | `mastercard_credit` | 599 | 1033 | 396 / 203 | 102 of 170 | `pending_sme` 578, `blocked_verification` 21 | `PASS` 578, `REJECTED_FINAL` 21 | 0 of 599 | 225 (38%) | 3, 4, 11, 19 |
| BR2 | MasterCard Fleet | `mastercard_fleet` | 371 | 554 | 286 / 85 | 85 of 177 | `blocked_verification` 371 | `REJECTED_FINAL` 371 | 0 of 371 | 196 (53%) | 1, 3, 4, 7, 16, 17 |
| BR3 | Valero Proprietary | `valero_proprietary` | 344 | 587 | 238 / 106 | 77 of 103 | `pending_sme` 344 | `PASS` 344 | 0 of 344 | 220 (64%) | 1, 3, 4, 11, 17 |
| BR4 | ECA/TeleCheck Service Check | `telecheck_check` | 134 | 174 | 114 / 20 | 28 of 44 | `pending_sme` 134 | `PASS` 134 | 0 of 134 | 134 (100%) | 1, 4, 5, 6, 8, 13, 14, 15, 16, 17, 18, 20 |
| BR5 | InComm Stored Value | `incomm_stored_value` | 238 | 390 | 184 / 54 | 72 of 152 | `pending_sme` 238 | `PASS` 238 | 0 of 238 | 238 (100%) | 1, 4, 13, 16, 17 |
| BR6 | ESI Loyalty (Canada) Stored Value | `esi_loyalty_canada_stored_value` | 231 | 379 | 177 / 54 | 68 of 140 | `pending_sme` 231 | `PASS` 231 | 0 of 231 | 231 (100%) | 1, 4, 5, 13, 16, 17 |
| BR7 | First Data Loyalty Solutions Loyalty | `fdls_loyalty` | 92 | 152 | 68 / 24 | 20 of 36 | `blocked_verification` 92 | `REJECTED_FINAL` 92 | 0 of 92 | 92 (100%) | 1, 4, 10, 12, 13, 16, 17 |
| BR8 | A Toda Hora Banco Popular EBT | `atoda_ebt` | 149 | 241 | 111 / 38 | 36 of 60 | `pending_sme` 149 | `PASS` 149 | 0 of 149 | 147 (99%) | 1, 2, 4, 9, 11, 13, 16, 17 |
| BR9 | Maestro Direct Debit | `maestro_debit` | 345 | 603 | 247 / 98 | 78 of 126 | `pending_sme` 321, `blocked_verification` 24 | `PASS` 321, `REJECTED_FINAL` 24 | 0 of 345 | 344 (100%) | 1, 2, 3, 4, 11, 13, 16, 17 |
| BR10 | Transactive EBT (Texas) EBT | `transactive_ebt` | 149 | 241 | 111 / 38 | 36 of 60 | `pending_sme` 149 | `PASS` 149 | 0 of 149 | 147 (99%) | 1, 2, 4, 9, 11, 13, 16, 17 |
| BR11 | Deluxe EBT | `deluxe_ebt` | 149 | 241 | 111 / 38 | 36 of 60 | `pending_sme` 149 | `PASS` 149 | 0 of 149 | 147 (99%) | 1, 2, 4, 9, 11, 13, 16, 17 |


**No BR is executable:** 0 of 2,801 TCs are `ready`; every TC is `pending_sme` or `blocked_verification`, and none has the contract status `needs_client_input` although all of them carry awaited client values (Terminal ID at least).


## 4. Defects per BR

| BR | Network / program | TCs | Unique defects that apply (S.No) | Test data defects | Test design defects | Defects | TCs with a defect |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| BR1 | MasterCard Credit | 599 | 3, 4, 11, 19 | 2 | 2 | 4 | 225 (38%) |
| BR2 | MasterCard Fleet | 371 | 1, 3, 4, 7, 16, 17 | 4 | 2 | 6 | 196 (53%) |
| BR3 | Valero Proprietary | 344 | 1, 3, 4, 11, 17 | 3 | 2 | 5 | 220 (64%) |
| BR4 | ECA/TeleCheck Service Check | 134 | 1, 4, 5, 6, 8, 13, 14, 15, 16, 17, 18, 20 | 5 | 7 | 12 | 134 (100%) |
| BR5 | InComm Stored Value | 238 | 1, 4, 13, 16, 17 | 2 | 3 | 5 | 238 (100%) |
| BR6 | ESI Loyalty (Canada) Stored Value | 231 | 1, 4, 5, 13, 16, 17 | 3 | 3 | 6 | 231 (100%) |
| BR7 | First Data Loyalty Solutions Loyalty | 92 | 1, 4, 10, 12, 13, 16, 17 | 3 | 4 | 7 | 92 (100%) |
| BR8 | A Toda Hora Banco Popular EBT | 149 | 1, 2, 4, 9, 11, 13, 16, 17 | 4 | 4 | 8 | 147 (99%) |
| BR9 | Maestro Direct Debit | 345 | 1, 2, 3, 4, 11, 13, 16, 17 | 4 | 4 | 8 | 344 (100%) |
| BR10 | Transactive EBT (Texas) EBT | 149 | 1, 2, 4, 9, 11, 13, 16, 17 | 4 | 4 | 8 | 147 (99%) |
| BR11 | Deluxe EBT | 149 | 1, 2, 4, 9, 11, 13, 16, 17 | 4 | 4 | 8 | 147 (99%) |
| **Total** |  | 2801 | 1–20 (unique) | 10 | 10 | 20 | 2,121 (76%) |


## 5. Unique defects across the run

**20 unique defects** (10 test data, 10 test design) replace the 77 per-BR rows of `11Brs AI validation.md`.

| S.No | Defect | Type | vs previous run (02-12) | Appears in | BRs | TCs |
| ---: | --- | --- | --- | --- | ---: | ---: |
| 1 | Provisional card data breaks the card layout | Test data | 🔴 Regression vs 02-12 | BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 10 | 1275 |
| 2 | PIN block missing | Test data | 🔴 Regression vs 02-12 | BR8, BR9, BR10, BR11 | 4 | 727 |
| 3 | EMV chip data is a placeholder | Test data | 🔴 Regression vs 02-12 | BR1, BR2, BR3, BR9 | 4 | 455 |
| 4 | Totals category data are placeholders | Test data | 🔴 Regression vs 02-12 | BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 11 | 392 |
| 5 | Wrong Card Type in Prompt Code | Test data | 🟠 Still open from 02-12 | BR4, BR6 | 2 | 291 |
| 6 | MICR data is not a MICR line | Test data | 🟢 Improved, still open | BR4 | 1 | 33 |
| 7 | Follow-on expiry kept in MMYY | Test data | 🔺 Re-classified: open item → defect | BR2 | 1 | 32 |
| 8 | Manually keyed check without driver's licence / check number | Test data | 🟡 Present in 02-12 too, not reported before | BR4 | 1 | 30 |
| 9 | EBT Data Segment misused | Test data | 🟡 Present in 02-12 too, not reported before | BR8, BR10, BR11 | 3 | 24 |
| 10 | Keyed loyalty test sends track data | Test data | 🔴 Regression vs 02-12 | BR7 | 1 | 21 |
| 11 | Void-of-Return precondition is 'any' | Test design | 🟡 Present in 02-12 too, not reported before | BR1, BR3, BR8, BR9, BR10, BR11 | 6 | 165 |
| 12 | Entry-mode variants are duplicates | Test design | 🟡 Present in 02-12 too, not reported before | BR7 | 1 | 84 |
| 13 | AVS / CVV option tests for a non-credit card | Test design | 🟡 Present in 02-12 too, not reported before | BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 8 | 68 |
| 14 | Contactless / mobile entry modes for a paper check | Test design | 🟡 Present in 02-12 too, not reported before | BR4 | 1 | 60 |
| 15 | Authorization Only generated for checks | Test design | 🆕 New in 08-12 | BR4 | 1 | 48 |
| 16 | Unsupported transaction generated as a positive | Test design | 🟡 Present in 02-12 too, not reported before (BR2); 🟠 Still open from 02-12 (BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11) | BR2, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 9 | 43 |
| 17 | Follow-on transaction sent without its original | Test design | 🟡 Present in 02-12 too, not reported before | BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 10 | 19 |
| 18 | Network Token response expected for a check | Test design | 🆕 New in 08-12 | BR4 | 1 | 4 |
| 19 | Negative test breaks more than one rule | Test design | 🟠 Still open from 02-12 | BR1 | 1 | 2 |
| 20 | Negative test expects approval | Test design | 🟡 Present in 02-12 too, not reported before | BR4 | 1 | 1 |


## 6. Unique defect table

Each defect appears once. The *Test cases* column lists, per BR, the number of TCs and the first TC ranges; the full list per BR is in `BR11_Run_08-12_Validation_Evidence\11Brs_AI_validation_unique_defect_register.csv`. Tags compare with the previous run (02-12): 🔴 regression, 🆕 new, 🟠 still open, 🟡 present before but not reported, 🔺 open item now a defect, 🟢 improved but still open.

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

**1275 TCs in 10 BRs**<br>• **BR2** MasterCard Fleet: 40 TCs (TC-000463, TC-000469 to TC-000477, …)<br>• **BR3** Valero Proprietary: 93 TCs (TC-000842, TC-000844 to TC-000850, …)<br>• **BR4** ECA/TeleCheck Service Check: 134 TCs (TC-002371, TC-002373 to TC-002375, …)<br>• **BR5** InComm Stored Value: 238 TCs (TC-002938 to TC-002949, TC-002951 to TC-002962, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 231 TCs (TC-002655 to TC-002666, TC-002668 to TC-002679, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 70 TCs (TC-002533, TC-002537 to TC-002540, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 77 TCs (TC-001843, TC-001845 to TC-001851, …)<br>• **BR9** Maestro Direct Debit: 238 TCs (TC-000006 to TC-000009, TC-000013 to TC-000015, …)<br>• **BR10** Transactive EBT (Texas) EBT: 77 TCs (TC-002019, TC-002021 to TC-002027, …)<br>• **BR11** Deluxe EBT: 77 TCs (TC-002195, TC-002197 to TC-002203, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**The provisional (awaiting-client) card values are not in the card's own layout.**<br><br>The delivery contract says client-awaited fields are *"sent as a provisional value of the element's own layout"*. This run fills Account Number with 24 random digits and Card Discretionary Block Data with 51 random digits (each element's maximum length) instead of a track-valid stand-in. Depending on the card program this breaks these rules:<br><br>**Track 2 data longer than 37 characters on swiped / contactless-MSR legs.** **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."*<br>• **BR2** MasterCard Fleet – 35 TCs<br>• **BR3** Valero Proprietary – 93 TCs<br>• **BR4** ECA/TeleCheck Service Check – 67 TCs<br>• **BR5** InComm Stored Value – 119 TCs<br>• **BR6** ESI Loyalty (Canada) Stored Value – 116 TCs<br>• **BR7** First Data Loyalty Solutions Loyalty – 70 TCs (loyalty swiped / contactless variants; the Loyalty request has no Table 005, so the entry mode is taken from the TC name)<br>• **BR8** A Toda Hora Banco Popular EBT – 77 TCs<br>• **BR9** Maestro Direct Debit – 165 TCs<br>• **BR10** Transactive EBT (Texas) EBT – 77 TCs<br>• **BR11** Deluxe EBT – 77 TCs<br><br>**Stored-value Account Number is 24 digits.** **Element 2** (p.364): *"Stored Value cards: The length of the Account Number should be 16 or 19 bytes."*<br>• **BR5** InComm Stored Value – 238 TCs<br>• **BR6** ESI Loyalty (Canada) Stored Value – 231 TCs<br><br>**Check Account Number is a 24-digit number - neither the MICR line nor a driver's licence, and different from Segment 110 MICR Data.** **Element 2** (p.364-365): *"All MICR data (scanned or manually entered) up to 23 bytes are included in this field. This data must also be included in MICR Data (Element No. 122)"*; ECA/TeleCheck positions 1–23 = *"MICR data or driver's license"*.<br>• **BR4** ECA/TeleCheck Service Check – 134 TCs<br><br>**Follow-on legs (reversal / completion / cancellation / TOR) repeat the 51-character provisional data instead of the 4-digit YYMM expiry.** §10.2.5.2 (p.105): *"The host message should only contain … Account Number … Expiration Date (Field format: YYMM)"*. PIPS 2025-1 §7.1.11 (p.53): *"Card data provided in a follow-on transaction must be partial Track 2 Data"* (PAN `=` YYMM).<br>• **BR2** MasterCard Fleet – 7 TCs (PIPS 2025-1 §7.1.11)<br>• **BR9** Maestro Direct Debit – 145 TCs (§10.2.5.2)<br><br>**Effect:** the messages are format-invalid even before the client cards arrive; positives cannot be approved and negatives cannot isolate their target.<br><br>**Prior run (02-12), all 10 BRs:** provisional values were layout-valid (e.g. 16-digit PAN + YYMM) - 0 such findings.<br><br>**Fix:** use a layout-valid stand-in per program (16/19-digit PAN with the card program's IIN, `=` YYMM + service code + discretionary data within 37; YYMM only on follow-ons where the program requires it).

</td>
<td align="left" valign="top">

*Example from BR5 – InComm Stored Value*<br><br>**Test case:** **TC-002938** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002938.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002938.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)); **Account Number** = `469628189228483781220135` (24 digits) ❌; **Card Discretionary Block Data** = `286478496591404019308216411277…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `029381`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number / Card Discretionary Block Data are random maximum-length strings, not a card layout.<br><br>**Corrected version.** e.g. `6011…` 16/19-digit stand-in, CDBD `YYMM` + service code + discretionary so that PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**727 TCs in 4 BRs**<br>• **BR8** A Toda Hora Banco Popular EBT: 131 TCs (TC-001843, TC-001845 to TC-001851, …)<br>• **BR9** Maestro Direct Debit: 334 TCs (TC-000001, TC-000003 to TC-000021, …)<br>• **BR10** Transactive EBT (Texas) EBT: 131 TCs (TC-002019, TC-002021 to TC-002027, …)<br>• **BR11** Deluxe EBT: 131 TCs (TC-002195, TC-002197 to TC-002203, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PIN block missing)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**PIN-debit and EBT originals are sent without an Encrypted PIN Block.**<br><br>**PIN debit** - §10.2.1.3 PIN Entry (p.96): *"All transactions—except the Purchase Reversal transaction—require PIN entry."*.<br><br>**EBT** - §10.5.1.2 PIN Entry (p.112): *"All transactions—except the Food Stamp Electronic Voucher transaction, Food Stamp Reversal (Void) transaction, and Cash Benefit Reversal (Void) transaction—require PIN entry."*; §10.5.1.3: *"the store's device must prompt for the PIN regardless of Account Number entry mode"*.<br><br>**727 TCs** send purchases / returns / authorizations / balance inquiries with `EncryptedPINBlockData` empty (the inline request marks it `omitted` - *CONDITIONAL_FIELD_OMITTED*). Only the "… on a POS terminal with online pin" variants carry a PIN block. The delivery contract says an awaited PIN block is sent as a provisional value - never an empty field.<br><br>**Appears in 4 BRs:**<br>• **BR8** A Toda Hora Banco Popular EBT – 131 of 149 TCs<br>• **BR9** Maestro Direct Debit – 334 of 345 TCs<br>• **BR10** Transactive EBT (Texas) EBT – 131 of 149 TCs<br>• **BR11** Deluxe EBT – 131 of 149 TCs<br><br>**Effect:** the host must decline these as PIN-required; positives cannot be approved.<br><br>**Prior run (02-12), all 4 BRs:** 0 such findings (PIN blocks were sent as hex stand-ins).<br><br>**Fix:** send a provisional KSN + PIN block on every PIN-required leg and list it under `awaiting_client_value`.

</td>
<td align="left" valign="top">

*Example from BR9 – Maestro Direct Debit*<br><br>**Test case:** **TC-000001** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-000001.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000001.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `371248789554378167851585` (24 digits); **Card Discretionary Block Data** = `914733602221481669147657955619…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000011`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `3549894327272156129203340811…` (999 characters); EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required transaction.<br><br>**Corrected version.** Encrypted PIN Block = KSN (16-20 hex) + 16-hex PIN block (provisional until the client test PIN is supplied).<br><br>---<br><br>*Example from BR8 – A Toda Hora Banco Popular EBT*<br><br>**Test case:** **TC-001843** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-001843.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001843.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `100570931205577685374251` (24 digits); **Card Discretionary Block Data** = `134296529904375557811046321830…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018431`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required transaction.<br><br>**Corrected version.** Encrypted PIN Block = KSN (16-20 hex) + 16-hex PIN block (provisional until the client test PIN is supplied).

</td>
</tr>

<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**455 TCs in 4 BRs**<br>• **BR1** MasterCard Credit: 143 TCs (TC-001211, TC-001213 to TC-001220, …)<br>• **BR2** MasterCard Fleet: 100 TCs (TC-000391, TC-000393 to TC-000400, …)<br>• **BR3** Valero Proprietary: 89 TCs (TC-000794, TC-000796 to TC-000801, …)<br>• **BR9** Maestro Direct Debit: 123 TCs (TC-000001, TC-000003 to TC-000023, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV chip data is a placeholder)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every EMV request carries a random 999-character placeholder instead of EMV chip data.**<br><br>**Element 190 EMV Chip Data** (p.478): *"EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included"*; the element is binary (*"All fields after the table length are in binary format"*).<br><br>**463 EMV legs in 455 TCs** send `EMVChipData` = 999 decimal digits (odd length, so not even binary/hex, no TLV, no AID), `EMVChipDataLength` = `999`, Segment 130 Length `2034` (`2035` in one negative), and `EMVAdditionalInformation` = 984 random letters/digits. The sidecar records the value as `awaiting_client_value` with replaceWith *"required spec input …\fact_resolution.json is missing or invalid"* - a generator build error, not a run-time expression the harness could substitute.<br><br>**Appears in 4 BRs:**<br>• **BR1** MasterCard Credit – 147 EMV legs in 143 TCs<br>• **BR2** MasterCard Fleet – 100 EMV legs in 100 TCs<br>• **BR3** Valero Proprietary – 89 EMV legs in 89 TCs<br>• **BR9** Maestro Direct Debit – 127 EMV legs in 123 TCs<br><br>**Effect:** every EMV positive will be rejected at the chip-data layer and no EMV negative can isolate its target rule. The producer's release gate still reports `PLACEHOLDER_IN_MESSAGE = 0`.<br><br>**Prior run (02-12):**<br>• BR1, BR2, BR9: 0 such legs - chip data was BCD-length-prefixed TLV.<br>• BR3: this BR had no EMV tests - the EMV family is new in this run (Valero is not named in §10.14.2.3, so its EMV support also needs SME confirmation).<br><br>**Fix:** restore `fact_resolution.json` / the EMV profile in the build input, regenerate, and make `PLACEHOLDER_IN_MESSAGE` fail on any `awaiting_client_value` whose replaceWith is an error text.

</td>
<td align="left" valign="top">

*Example from BR1 – MasterCard Credit*<br><br>**Test case:** **TC-001211** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-001211.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001211.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit); **Account Number** = `5193551182961217` (16 digits); **Card Discretionary Block Data** = `300620102903748` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `012111`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0871109815773866829538915912…` (999 characters) ❌; EMV Additional Information = `XPXZRQBX814S3CAQ0ZNJ…` (984 chars).<br><br>**What is wrong.** EMV Chip Data is not EMV data (no TLV, no 9F06/84 AID, odd length); Chip Data Length and Segment 130 Length are derived from the placeholder.<br><br>**Corrected version.** BCD length prefix + TLV built from the EMV profile (e.g. 9F26, 9F27, 9F10, 9F37, 9F36, 95, 9A, 9C, 9F02, 5F2A, 82, 9F1A, 9F33, 9F34, 9F35, 84/9F06), Chip Data Length = binary byte count.

</td>
</tr>

<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**392 TCs in 11 BRs**<br>• **BR1** MasterCard Credit: 74 TCs (TC-001229 to TC-001230, TC-001258 to TC-001259, …)<br>• **BR2** MasterCard Fleet: 35 TCs (TC-000407 to TC-000408, TC-000432 to TC-000433, …)<br>• **BR3** Valero Proprietary: 51 TCs (TC-000808 to TC-000809, TC-000832 to TC-000833, …)<br>• **BR4** ECA/TeleCheck Service Check: 12 TCs (TC-002383, TC-002414, …)<br>• **BR5** InComm Stored Value: 52 TCs (TC-002948 to TC-002949, TC-002961 to TC-002962, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 48 TCs (TC-002665 to TC-002666, TC-002678 to TC-002679, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 12 TCs (TC-002550 to TC-002551, TC-002579 to TC-002580, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 20 TCs (TC-001861 to TC-001862, TC-001890 to TC-001891, …)<br>• **BR9** Maestro Direct Debit: 48 TCs (TC-000020 to TC-000021, TC-000050 to TC-000051, …)<br>• **BR10** Transactive EBT (Texas) EBT: 20 TCs (TC-002037 to TC-002038, TC-002066 to TC-002067, …)<br>• **BR11** Deluxe EBT: 20 TCs (TC-002213 to TC-002214, TC-002242 to TC-002243, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are placeholders)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Every Totals Request sends placeholder category totals (Card Label = random digits).**<br><br>**§12.6 Totals Data Segment** (p.237): *"Field Nos. 15–17 are sent up to a maximum of 18 times—once for each of the following card types—in the order shown and only when data occurs for a card type. Use Card Labels (in parentheses) instead of field numbers to identify total buckets."* Element 13 (p.372-373) lists the labels (CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1-SV4, ECA, EWIC, EK).<br><br>**All 392 totals TCs** send Card Label = a random 4-digit number (e.g. `7740`), Card Type Total Count `00001`, Card Type Total Amount `00000000` and Grand Total `00000000` although the totalled leg was $15.00. Sidecar: *"CARD_LABEL_MISSING: required spec input …fact_resolution.json is missing or invalid"*.<br><br>**Appears in 11 BRs:**<br>• **BR1** MasterCard Credit – 74 totals TCs; expected label **CC**<br>• **BR2** MasterCard Fleet – 35 totals TCs; expected label **FL**<br>• **BR3** Valero Proprietary – 51 totals TCs; expected label **PR**<br>• **BR4** ECA/TeleCheck Service Check – 12 totals TCs; expected label **ECA**<br>• **BR5** InComm Stored Value – 52 totals TCs; expected label **SV2 (SV1/SV3/SV4 by transaction)**<br>• **BR6** ESI Loyalty (Canada) Stored Value – 48 totals TCs; expected label **SV2 (SV1/SV3/SV4 by transaction)**<br>• **BR7** First Data Loyalty Solutions Loyalty – 12 totals TCs; expected label **the payment card's bucket (loyalty is not a totals bucket)**<br>• **BR8** A Toda Hora Banco Popular EBT – 20 totals TCs; expected label **EF**<br>• **BR9** Maestro Direct Debit – 48 totals TCs; expected label **DB**<br>• **BR10** Transactive EBT (Texas) EBT – 20 totals TCs; expected label **EF**<br>• **BR11** Deluxe EBT – 20 totals TCs; expected label **EF**<br><br>**Effect:** the "(totals include it)" assertion of these TCs cannot be checked; the request itself is invalid.<br><br>**Prior run (02-12):** wrong labels only in BR4 8, BR5 48, BR6 48 TCs; all other labels were real codes - now every totals leg of every BR is affected.<br><br>**Fix:** same root cause as the EMV placeholder; send the bucket label of the totalled card family with the count/amount of the preceding legs.

</td>
<td align="left" valign="top">

*Example from BR1 – MasterCard Credit*<br><br>**Test case:** **TC-001229** (BR1_TS1_TC18)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-001229.step1.purchase.json`, `TD-TC-001229.step2.reversal.json`, `TD-TC-001229.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001229.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; Totals Date `111111`; Grand Total `00000000`; **Card Label** = `7740` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is not an Element 13 code and the count/amount/grand total contradict the totalled transaction.<br><br>**Corrected version.** Card Label = the bucket of the totalled card family (CC), left-aligned and space-filled to 4; count `00001`, amount `00001500`, Grand Total `00001500` (for one $15.00 leg).

</td>
</tr>

<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**291 TCs in 2 BRs**<br>• **BR4** ECA/TeleCheck Service Check: 114 TCs (TC-002371, TC-002373 to TC-002375, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 177 TCs (TC-002655, TC-002660 to TC-002661, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Wrong Card Type in Prompt Code)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**The Prompt Code Card Type belongs to another card program.**<br><br>**Appears in 2 BRs:**<br>• **BR4** ECA/TeleCheck Service Check – sends `041`, needs `046`. Appendix E (p.518/521) gives `041` = *Certegy (Formerly Telecredit) Check* and `046` = *ECA/TeleCheck Service*. **114 positive TCs** (and every other financial leg of the BR). Prior run (02-12): same defect, 166 TCs.<br>• **BR6** ESI Loyalty (Canada) Stored Value – sends `078`, needs `079`. Appendix C (p.511) types InComm and Safeway as *"Stored value/Phone/Gift"* but authorizer 24 *"ESI Loyalty (Canada)"* as *"Stored Value"* only, and Appendix E (p.519/522) gives `078` = *Phone* stored value and `079` = *Stored value*. Appendix C does not map authorizers to prompt codes, so the SME should confirm `079` (as in the 02-12 report). **177 positive TCs** (and every other financial leg of the BR). Prior run (02-12): same defect, 415 TCs.<br><br>**Fix:** Prompt Code card type `046` for ECA/TeleCheck; `079` for ESI Loyalty (Canada) stored value (after the SME confirms it, as in the 02-12 report).

</td>
<td align="left" valign="top">

*Example from BR4 – ECA/TeleCheck Service Check*<br><br>**Test case:** **TC-002371** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002371.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002371.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ❌; **Account Number** = `620449960574665582753227` (24 digits); **Card Discretionary Block Data** = `610377381588095540164375087949…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023711`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T977790086A310262605792930154C855170` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Card Type `041` belongs to another card program.<br><br>**Corrected version.** Prompt Code = transaction type + `046`.<br><br>---<br><br>*Example from BR6 – ESI Loyalty (Canada) Stored Value*<br><br>**Test case:** **TC-002655** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002655.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002655.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ❌; **Account Number** = `728497614040215421241406` (24 digits); **Card Discretionary Block Data** = `039021526243764923924945078158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `026551`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Card Type `078` belongs to another card program.<br><br>**Corrected version.** Prompt Code = transaction type + `079`.

</td>
</tr>

<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**33 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-002398 to TC-002402<br>TC-002466 to TC-002471<br>TC-002474<br>TC-002477 to TC-002482<br>TC-002485<br>TC-002488 to TC-002493<br>TC-002496<br>TC-002499 to TC-002504<br>TC-002507<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(MICR data is not a MICR line)<br><br>🟢 **Improved, still open**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**MICR Data in Segment 110 is random letters/digits, not a MICR line.**<br><br>**§12.9** (p.242-243): MICR readers send a *"Full MICR Line – TAC Format"* (`T999999999A999999999999999999C999999`) or *"RAW TOAD"* (`T123456780T0301 123D456D7O`).<br><br>**33 legs in 33 TCs** send e.g. `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8`.<br><br>**Prior run (02-12):** 118 TCs - improved, still open.<br><br>**Fix:** a TAC or TOAD MICR line consistent with the Account Number.

</td>
<td align="left" valign="top">

**Test case:** **TC-002398** (BR1_TS1_TC22)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002398.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002398.json, void_return):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `U` + `041` (Void of a Merchandise Return, Certegy (Formerly Telecredit) Check); **Account Number** = `185261008162576940196315` (24 digits); **Card Discretionary Block Data** = `684963199048654819971998284237…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023981`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `112`.** **MICR Data** = `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8` ❌; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** MICR Data is not MICR.<br><br>**Corrected version.** e.g. `T977790086A310262605792930154C855170` (TAC).

</td>
</tr>

<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**32 TCs** in **BR2** MasterCard Fleet<br>TC-000514 to TC-000517<br>TC-000519 to TC-000524<br>TC-000539 to TC-000542<br>TC-000544 to TC-000549<br>TC-000626 to TC-000631<br>TC-000636 to TC-000641<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on expiry kept in MMYY)<br><br>🔺 **Re-classified: open item → defect**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR2 – MasterCard Fleet.<br><br>**Follow-ons of keyed MasterCard Fleet originals repeat the keyed MMYY expiry instead of YYMM.**<br><br>**PIPS 2025-1 §7.1.11 Track Support Requirements** (p.53): *"Card data provided in a follow-on transaction must be partial Track 2 Data … Partial Track 2 Data consists of the Primary Account Number, followed by "=" sign … followed by the 4-digit expiration date (Storage format: YYMM)."* ATL105 §10.1.8.2 (p.94-95) says the same for MasterCard Fleet.<br><br>**36 follow-on legs in 32 TCs** (originals keyed `01x`/`79x`) send e.g. `0231` - read as YYMM that is month 31. The MasterCard Credit BR of the same run converts correctly (`0330` → `3003`).<br><br>**Prior run (02-12):** raised as an SME open item (S36, 66 TCs). PIPS §7.1.11 now settles it for the fleet card, so it is a defect.<br><br>**Fix:** convert MMYY to YYMM on follow-ons.

</td>
<td align="left" valign="top">

**Test case:** **TC-000519** (BR1_TS5_TC10)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved*<br><br>**Files:** `TD-TC-000519.step1.purchase.json`, `TD-TC-000519.step2.reversal.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000519.step1.purchase.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `072`.** **Prompt Code** = `0` + `080` (POS Purchase/Capture, MasterCard fleet); **Account Number** = `5560925944453306` (16 digits); **Card Discretionary Block Data** = `1230` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `005191`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 2 (TD-TC-000519.step2.reversal.json, reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `078`.** **Prompt Code** = `8` + `080` (Purchase reversal, MasterCard fleet); **Account Number** = `5560925944453306` (16 digits); **Card Discretionary Block Data** = `1230` (4 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `005191`; **Approval Number** = `A8ZB2N`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** Follow-on CDBD is the MMYY value of the keyed original.<br><br>**Corrected version.** Follow-on CDBD = YYMM (e.g. `0231` → `3102`).

</td>
</tr>

<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**30 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-002425<br>TC-002427 to TC-002429<br>TC-002432<br>TC-002434 to TC-002438<br>TC-002441 to TC-002442<br>TC-002444<br>TC-002487 to TC-002496<br>TC-002511<br>TC-002515<br>TC-002519<br>TC-002523<br>TC-002527<br>TC-002530 to TC-002531<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Manually keyed check without driver's licence / check number)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**Manually keyed check requests omit the driver's licence, state code and check number.**<br><br>**§10.8.1.2** (p.132): *"The following check processors require driver's license data and the alphabetical State Code … for check processing when manual data entry is used: • SCAN (ETC) • ECA/ TeleCheck® service"*; **§12.9** Check Number (p.244): *"Required for manually keyed check data."*<br><br>**37 keyed legs (30 TCs)** send Table 005 = `01x` with Driver's License, State Code and Check Number empty.<br><br>**Prior run (02-12):** 18 TCs, not reported.<br><br>**Fix:** keyed check = driver's licence + alphabetical State Code + check number.

</td>
<td align="left" valign="top">

**Test case:** **TC-002425** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved*<br><br>**File:** `TD-TC-002425.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002425.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `881829730464483848576224` (24 digits); **Card Discretionary Block Data** = `119498318907614128899960363057…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024251`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T844928547A681719011456212477C942740` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Keyed check without the identification the spec requires.<br><br>**Corrected version.** Driver's License `D1234567`, State Code `GA`, Check Number `1001` (MICR optional).

</td>
</tr>

<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**24 TCs in 3 BRs**<br>• **BR8** A Toda Hora Banco Popular EBT: 8 TCs (TC-001853, TC-001884, …)<br>• **BR10** Transactive EBT (Texas) EBT: 8 TCs (TC-002029, TC-002060, …)<br>• **BR11** Deluxe EBT: 8 TCs (TC-002205, TC-002236, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EBT Data Segment misused)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**"Purchase/Capture with optional EBT Data Segment" sends eWIC-only data and a voucher number on an ordinary SNAP purchase.**<br><br>**§12.4 EBT Data Segment** (p.232-233): Voucher ID *"Identifies the preprinted EBT voucher used in a local Approval transaction"*; WIC Discount Amount *"Identifies discounts/cents-off coupon amounts unique to eWIC transactions"*; WIC Product Data *"Identifies data unique to eWIC transactions"*. **§10.5.2** (p.114): electronic vouchers *"electronically submit food stamp approvals received over the phone"* (with the phone Approval Number).<br><br>**24 TCs** (8 per EBT BR; Card Type `073`, non-eWIC authorizer) send a Voucher ID, a 40-character WIC Discount Amount and ~3,000 random characters of WIC Product Data (Segment 103 Length `3066`), without a PIN block or an Approval Number.<br><br>**Appears in 3 BRs:**<br>• **BR8** A Toda Hora Banco Popular EBT – 8 TCs<br>• **BR10** Transactive EBT (Texas) EBT – 8 TCs<br>• **BR11** Deluxe EBT – 8 TCs<br><br>**Prior run (02-12), all 3 BRs:** same 8 TCs, not reported.<br><br>**Fix:** for the optional segment send only fields that apply to a SNAP purchase (e.g. Clerk ID); test the electronic voucher as its own transaction with the phone Approval Number.

</td>
<td align="left" valign="top">

*Example from BR8 – A Toda Hora Banco Popular EBT*<br><br>**Test case:** **TC-001853** (BR1_TS1_TC9)<br><br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br><br>**File:** `TD-TC-001853.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001853.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 103, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `694603198670751648153926` (24 digits); **Card Discretionary Block Data** = `270227365218141491820325741020…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `018531`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 103 (EBT Data), Length `3066`.** Voucher ID `7897581274`; WIC Discount Amount `000000000000…` (40 chars); WIC Product Data `JUOI3R8EAEP2M0XC…` (3001 chars) ❌.<br><br>**What is wrong.** eWIC fields and a voucher number on a normal food-stamp purchase.<br><br>**Corrected version.** Segment 103 with Clerk ID only (or omit it); voucher clear tested separately.

</td>
</tr>

<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**21 TCs** in **BR7** First Data Loyalty Solutions Loyalty<br>TC-002587<br>TC-002591 to TC-002594<br>TC-002596 to TC-002603<br>TC-002605 to TC-002606<br>TC-002608<br>TC-002637 to TC-002638<br>TC-002645<br>TC-002649<br>TC-002653<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Keyed loyalty test sends track data)<br><br>🔴 **Regression vs 02-12**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR7 – First Data Loyalty Solutions Loyalty.<br><br>**"Manual / Keyed" loyalty tests send 51 characters of card data instead of the keyed expiry.**<br><br>**§10.9.1.2 Manual Entry** (p.135): *"the device should prompt for manual entry of the Account Number and Expiration Date (MMYY) … When no expiration data is present, the device sends a default value of 1249 (MMYY)."*<br><br>**21 TCs**.<br><br>**Prior run (02-12):** 0 (keyed loyalty legs sent MMYY).<br><br>**Fix:** CDBD = `MMYY` (or `1249`).

</td>
<td align="left" valign="top">

**Test case:** **TC-002587** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved*<br><br>**File:** `TD-TC-002587.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002587.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `691834014488643659642942` (24 digits); **Card Discretionary Block Data** = `810060998729923334774649889379…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025871`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `358460`; Points to Redeem `418667`; Coupon ID `5866559742765021728`; Coupon Amount `73619294` ($736,192.94); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** Keyed transaction carrying swiped-style data.<br><br>**Corrected version.** CDBD = `1249`.

</td>
</tr>

<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**165 TCs in 6 BRs**<br>• **BR1** MasterCard Credit: 40 TCs (TC-001634 to TC-001638, TC-001643 to TC-001647, …)<br>• **BR3** Valero Proprietary: 35 TCs (TC-001059 to TC-001063, TC-001068 to TC-001072, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 20 TCs (TC-001945 to TC-001949, TC-001953 to TC-001957, …)<br>• **BR9** Maestro Direct Debit: 30 TCs (TC-000261 to TC-000265, TC-000270 to TC-000274, …)<br>• **BR10** Transactive EBT (Texas) EBT: 20 TCs (TC-002121 to TC-002125, TC-002129 to TC-002133, …)<br>• **BR11** Deluxe EBT: 20 TCs (TC-002297 to TC-002301, TC-002305 to TC-002309, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>**198 void legs in 165 TCs** link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (no basis). If the return is declined the void is still sent - a negative can then pass for the wrong reason. In the "void twice" TCs the second void also points back to the return with `any`, so it does not require the first void to have closed the return (checked in MasterCard Credit, e.g. TC-001637).<br><br>**Appears in 6 BRs:**<br>• **BR1** MasterCard Credit – 48 void legs in 40 TCs<br>• **BR3** Valero Proprietary – 42 void legs in 35 TCs<br>• **BR8** A Toda Hora Banco Popular EBT – 24 void legs in 20 TCs<br>• **BR9** Maestro Direct Debit – 36 void legs in 30 TCs<br>• **BR10** Transactive EBT (Texas) EBT – 24 void legs in 20 TCs<br>• **BR11** Deluxe EBT – 24 void legs in 20 TCs<br><br>**Prior run (02-12):** present in every one of these BRs (BR1 42, BR3 31, BR8 41, BR9 32, BR10 41, BR11 41 TCs); raised for MasterCard Credit in the 27-11 report, not in the 02-12 report.<br><br>**Fix:** `requires_prior_outcome = approved` with a basis.

</td>
<td align="left" valign="top">

*Example from BR1 – MasterCard Credit*<br><br>**Test case:** **TC-001636** (BR1_TS21_TC4)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-001636.step1.return.json`, `TD-TC-001636.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001636.step1.return.json, return):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `7` + `020` (Merchandise return, Credit); **Account Number** = `5149718265216034` (16 digits); **Card Discretionary Block Data** = `300720181048373` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `016361`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `4710077722359232126268420320…` (999 characters); EMV Additional Information = `QCXUPV1XKL2QZ2JQD8EN…` (984 chars).<br><br>**Step 2 (TD-TC-001636.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `078`.** **Prompt Code** = `U` + `020` (Void of a Merchandise Return, Credit); **Account Number** = `5149718265216034` (16 digits); **Card Discretionary Block Data** = `3007` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `016361`; **Approval Number** = `O1BUQA`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** `tx_legs` step 2 (void of the return) has `requires_prior_outcome = any` and no `prior_outcome_basis`, while its sidecar lists Approval Number as `runtime_link` = `<ApprovalNumber from step 1 response>` - the void runs even when step 1 was declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` (basis: the Approval Number of the return), so the harness reports INCONCLUSIVE when the return is not approved.

</td>
</tr>

<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**84 TCs** in **BR7** First Data Loyalty Solutions Loyalty<br>TC-002533<br>TC-002537 to TC-002540<br>TC-002545 to TC-002552<br>TC-002554 to TC-002555<br>TC-002557<br>TC-002565<br>TC-002569 to TC-002572<br>TC-002574 to TC-002581<br>TC-002583 to TC-002584<br>TC-002586 to TC-002587<br>TC-002591 to TC-002594<br>TC-002596 to TC-002603<br>TC-002605 to TC-002606<br>TC-002608 to TC-002609<br>TC-002613 to TC-002616<br>TC-002618 to TC-002625<br>TC-002627 to TC-002628<br>TC-002630 to TC-002632<br>…<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Entry-mode variants are duplicates)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR7 – First Data Loyalty Solutions Loyalty.<br><br>**The four entry-mode variants (Magnetic Stripe / Manual / Contactless MSR / Contactless Mobile) produce the same message.**<br><br>The **Loyalty Card Transaction Request** (§11.2.1, p.174-175) carries only Segments 100, 108 and 114 - there is no Segment 111, so Table 005 (POS Entry Mode) cannot be sent. The producer itself rejects all 92 TCs: *"RULE_CHECK_UNEVALUABLE: LEG-ENTRY-MODE … could not be read"* and *"SCENARIO_PARAMETER_NOT_PLACED"*.<br><br>**84 TCs** are structurally identical to their siblings (only random values differ).<br><br>**Prior run (02-12):** 72 TCs, not reported.<br><br>**Fix:** one TC per distinct message (keep swipe and keyed only, with keyed = MMYY).

</td>
<td align="left" valign="top">

**Test case:** **TC-002533** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002533.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-002533.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `335255275063877514803369` (24 digits); **Card Discretionary Block Data** = `163724569743552008740321616158…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `025331`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `952249`; Points to Redeem `280778`; Coupon ID `1953227481757723232`; Coupon Amount `94214483` ($942,144.83); **Update Code** = `` ; Payment Tender Type `VS`.<br><br>**What is wrong.** Entry mode is part of the TC name but not of the message.<br><br>**Corrected version.** Collapse the variants.

</td>
</tr>

<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**68 TCs in 8 BRs**<br>• **BR4** ECA/TeleCheck Service Check: 8 TCs (TC-002391, TC-002393, …)<br>• **BR5** InComm Stored Value: 8 TCs (TC-003014, TC-003016, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 8 TCs (TC-002731, TC-002733, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 8 TCs (TC-002555, TC-002557, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 8 TCs (TC-001866, TC-001868, …)<br>• **BR9** Maestro Direct Debit: 12 TCs (TC-000027, TC-000029, …)<br>• **BR10** Transactive EBT (Texas) EBT: 8 TCs (TC-002042, TC-002044, …)<br>• **BR11** Deluxe EBT: 8 TCs (TC-002218, TC-002220, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Address-verification (AVS) and card-verification (CVV) option tests are generated for non-credit programs.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3); device option 174 (p.520) applies *"For manually keyed credit card sale transactions"*.<br><br>**Stored value (BR5, BR6):** §10.7.5 Postal Code Capture (p.130-131) lets the device send the ZIP Code in Table 003, but *"The value of the ZIP Code™ is not validated by the issuer and does not have any bearing on the approval or decline of a transaction. The ZIP Code™ is used for reporting purposes only."* - so sending Table 003 is valid, while expecting *"AVS or NVS or Both Information returned"* is not; the CVV variants remain not applicable.<br><br>**Loyalty (BR7):** In the Loyalty Card Transaction Request the tables cannot even be sent - it has no Segment 111 (§11.2.1, p.174-175); the producer's own release check flags these TCs `CONF_G3_TABLE_MISSING`.<br><br>TCs named "… sending avs = true (AVS or NVS or Both Information returned)" and "… with CVV Information (match), result returned → approved".<br><br>**Appears in 8 BRs:**<br>• **BR4** ECA/TeleCheck Service Check – 8 TCs (check)<br>• **BR5** InComm Stored Value – 8 TCs (stored value)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 8 TCs (stored value)<br>• **BR7** First Data Loyalty Solutions Loyalty – 8 TCs (loyalty)<br>• **BR8** A Toda Hora Banco Popular EBT – 8 TCs (EBT)<br>• **BR9** Maestro Direct Debit – 12 TCs (PIN debit)<br>• **BR10** Transactive EBT (Texas) EBT – 8 TCs (EBT)<br>• **BR11** Deluxe EBT – 8 TCs (EBT)<br><br>**Prior run (02-12):**<br>• BR4, BR5, BR6, BR7, BR8, BR10, BR11: 3 TCs, not reported - now more.<br>• BR9: 2 TCs, not reported - now more.<br><br>**Fix:** generate AVS/CVV scenarios only for the credit brands listed in Table 004.

</td>
<td align="left" valign="top">

*Example from BR9 – Maestro Direct Debit*<br><br>**Test case:** **TC-000027** (BR1_TS1_TC25)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved*<br><br>**File:** `TD-TC-000027.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000027.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `371248789554378167851585` (24 digits); **Card Discretionary Block Data** = `914733602221481669147657955619…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000271`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `077`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>• Table `003` = `51805875646940832607492189256`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `3549894327272156129203340811…` (999 characters); EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** AVS/CVV is not a feature of this card program.<br><br>**Corrected version.** Remove the AVS/CVV variants for this BR.

</td>
</tr>

<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**60 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-002405<br>TC-002407 to TC-002409<br>TC-002412 to TC-002418<br>TC-002421 to TC-002422<br>TC-002424<br>TC-002445<br>TC-002447 to TC-002449<br>TC-002452 to TC-002458<br>TC-002461 to TC-002462<br>TC-002464<br>TC-002476 to TC-002485<br>TC-002498 to TC-002507<br>TC-002510<br>TC-002512<br>TC-002514<br>TC-002516<br>TC-002518<br>TC-002520<br>…<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Contactless / mobile entry modes for a paper check)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**Paper checks are "tapped": contactless MSR (`91`) and contactless mobile (`82`) entry modes are generated for check transactions.**<br><br>**§10.8.1** (p.132) defines only *"Swiped entry requirements"* (MICR data) and *"Manual entry requirements"* (driver's licence) for check processors.<br><br>**60 TCs** (names "Contactless Magnetic Stripe …" / "Contactless Mobile Commerce Device …").<br><br>**Prior run (02-12):** 93 TCs, not reported.<br><br>**Fix:** limit check entry modes to MICR read (`90x`) and keyed (`01x`).

</td>
<td align="left" valign="top">

**Test case:** **TC-002405** (BR1_TS2_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-002405.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002405.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `856206178506450507261733` (24 digits); **Card Discretionary Block Data** = `232207566238438131934763429420…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024051`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `911` → 91 = Full contactless magnetic stripe read ❌<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T744021258A767024775343393829C976922` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** A check cannot be read contactlessly.<br><br>**Corrected version.** Table 005 = `901` (MICR) or `011` (keyed).

</td>
</tr>

<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**48 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-002465 to TC-002474<br>TC-002476 to TC-002485<br>TC-002487 to TC-002496<br>TC-002498 to TC-002507<br>TC-002513 to TC-002516<br>TC-002525 to TC-002528<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Authorization Only generated for checks)<br><br>🆕 **New in 08-12**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**A new Authorization Only family was generated for check processing.**<br><br>**§10.8.2 Supported Transaction Types** (p.132): *"The following transaction is supported for check processing: • Purchase"*.<br><br>**48 TCs** use Transaction Type `3` (POS Authorization Only): positives "Authorization Only → approved", "Authorization Only, then Purchase/Capture (completed for a higher/lower final amount)", totals flows, and negatives built on it (the negative cannot isolate its target because the base transaction is itself unsupported).<br><br>**Prior run (02-12):** 1 TC with `3` (a single "support to confirm" test) - this family is new.<br><br>**Fix:** remove the family (keep one "not supported → declined" negative).

</td>
<td align="left" valign="top">

**Test case:** **TC-002465** (BR1_TS5_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br><br>**File:** `TD-TC-002465.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002465.json, auth_only):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `041` (POS Authorization Only, Certegy (Formerly Telecredit) Check); **Account Number** = `872701971979550063965095` (24 digits); **Card Discretionary Block Data** = `530272312298384450439007511449…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024651`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T066873150A536903716522086480C527320` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Authorization Only is not a check transaction.<br><br>**Corrected version.** Purchase/Capture only.

</td>
</tr>

<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**43 TCs in 9 BRs**<br>• **BR2** MasterCard Fleet: 5 TCs (TC-000478 to TC-000482)<br>• **BR4** ECA/TeleCheck Service Check: 8 TCs (TC-002395 to TC-002397, TC-002399, …)<br>• **BR5** InComm Stored Value: 2 TCs (TC-003017 to TC-003018)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 3 TCs (TC-002734 to TC-002735, TC-002738)<br>• **BR7** First Data Loyalty Solutions Loyalty: 7 TCs (TC-002558 to TC-002564)<br>• **BR8** A Toda Hora Banco Popular EBT: 5 TCs (TC-001869 to TC-001871, TC-001873 to TC-001874)<br>• **BR9** Maestro Direct Debit: 3 TCs (TC-000030 to TC-000031, TC-000033)<br>• **BR10** Transactive EBT (Texas) EBT: 5 TCs (TC-002045 to TC-002047, TC-002049 to TC-002050)<br>• **BR11** Deluxe EBT: 5 TCs (TC-002221 to TC-002223, TC-002225 to TC-002226)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟡 **Present in 02-12 too, not reported before** (BR2)<br>🟠 **Still open from 02-12** (BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11)

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are generated as positive tests with no expected result.**<br><br>**Appears in 9 BRs:**<br>• **BR2** MasterCard Fleet – 5 TCs - PIPS 2025-1 §7.1.1 (p.51) does not list `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation<br>• **BR4** ECA/TeleCheck Service Check – 8 TCs - §10.8.2 (p.132) does not list `6` Mail/Phone Purchase, `7` Merchandise return, `8` Purchase reversal, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation, `Z` Time-out Reversal<br>• **BR5** InComm Stored Value – 2 TCs - §10.7.3 (p.128) does not list `6` Mail/Phone Purchase, `B` Mail/Phone Authorization Only<br>• **BR6** ESI Loyalty (Canada) Stored Value – 3 TCs - §10.7.3 (p.128) does not list `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only<br>• **BR7** First Data Loyalty Solutions Loyalty – 7 TCs - §10.9.2/§10.9.3 (p.135-136) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `7` Merchandise return, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation<br>• **BR8** A Toda Hora Banco Popular EBT – 5 TCs - §10.5.3 (p.114) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation<br>• **BR9** Maestro Direct Debit – 3 TCs - §10.2.2 (p.97) does not list `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only<br>• **BR10** Transactive EBT (Texas) EBT – 5 TCs - §10.5.3 (p.114) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation<br>• **BR11** Deluxe EBT – 5 TCs - §10.5.3 (p.114) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation<br><br>The TCs are named "… (support to confirm) → outcome awaits SME" with polarity Positive. The producer's own audit flags them `H-NO-EXPECT`: *"the spec's support list omits this transaction - SME-blocked, no approval expected"*.<br><br>**Prior run (02-12):**<br>• BR2: 16 TCs.<br>• BR4: 8 TCs.<br>• BR5: 2 TCs.<br>• BR6, BR9: 3 TCs.<br>• BR7: 6 TCs.<br>• BR8, BR10, BR11: 5 TCs.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original, or drop them.

</td>
<td align="left" valign="top">

*Example from BR4 – ECA/TeleCheck Service Check*<br><br>**Test case:** **TC-002395** (BR1_TS1_TC19)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-002395.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002395.json, moto_purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `041` (Mail/Phone Purchase, Certegy (Formerly Telecredit) Check); **Account Number** = `660393799711586607730637` (24 digits); **Card Discretionary Block Data** = `917818778602281389175494766023…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023951`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T343855994A875031778896155333C233140` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** A transaction outside the spec's support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**19 TCs in 10 BRs**<br>• **BR2** MasterCard Fleet: 1 TC (TC-000480)<br>• **BR3** Valero Proprietary: 1 TC (TC-000867)<br>• **BR4** ECA/TeleCheck Service Check: 5 TCs (TC-002398 to TC-002402)<br>• **BR5** InComm Stored Value: 2 TCs (TC-003019 to TC-003020)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 2 TCs (TC-002736 to TC-002737)<br>• **BR7** First Data Loyalty Solutions Loyalty: 1 TC (TC-002562)<br>• **BR8** A Toda Hora Banco Popular EBT: 2 TCs (TC-001872 to TC-001873)<br>• **BR9** Maestro Direct Debit: 1 TC (TC-000032)<br>• **BR10** Transactive EBT (Texas) EBT: 2 TCs (TC-002048 to TC-002049)<br>• **BR11** Deluxe EBT: 2 TCs (TC-002224 to TC-002225)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Reversal / cancellation / void tests are sent as single-step TCs with no original transaction.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "not supported → declined" or "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and ships them.<br><br>**Appears in 10 BRs (19 TCs):**<br>• **BR2** MasterCard Fleet – TC-000480<br>• **BR3** Valero Proprietary – TC-000867<br>• **BR4** ECA/TeleCheck Service Check – TC-002398, TC-002399, TC-002400, TC-002401, TC-002402<br>• **BR5** InComm Stored Value – TC-003019, TC-003020<br>• **BR6** ESI Loyalty (Canada) Stored Value – TC-002736, TC-002737<br>• **BR7** First Data Loyalty Solutions Loyalty – TC-002562<br>• **BR8** A Toda Hora Banco Popular EBT – TC-001872, TC-001873<br>• **BR9** Maestro Direct Debit – TC-000032<br>• **BR10** Transactive EBT (Texas) EBT – TC-002048, TC-002049<br>• **BR11** Deluxe EBT – TC-002224, TC-002225<br><br>**Prior run (02-12), all 10 BRs:** same pattern, not reported.<br><br>**Fix:** precede each with its original (purchase / return / authorization) step.

</td>
<td align="left" valign="top">

*Example from BR4 – ECA/TeleCheck Service Check*<br><br>**Test case:** **TC-002398** (BR1_TS1_TC22)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Void of a Merchandise Return (not supported for this card) → declined (to confirm)*<br><br>**File:** `TD-TC-002398.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002398.json, void_return):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `U` + `041` (Void of a Merchandise Return, Certegy (Formerly Telecredit) Check); **Account Number** = `185261008162576940196315` (24 digits); **Card Discretionary Block Data** = `684963199048654819971998284237…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023981`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `021` → 02 = Magnetic stripe read, partial track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `112`.** **MICR Data** = `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Follow-on with no original.<br><br>**Corrected version.** Original step + follow-on step.

</td>
</tr>

<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**4 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-002473<br>TC-002484<br>TC-002495<br>TC-002506<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Network Token response expected for a check)<br><br>🆕 **New in 08-12**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**"Authorization Only (Network Token Data Response returned) → approved" is generated for checks.** Network Token Data (Segments 153/154) carries card-network token data; a check has no network token, and the base transaction (Authorization Only) is not supported for checks (§10.8.2, p.132).<br><br>**4 TCs**.<br><br>**Prior run (02-12):** 0 - new.<br><br>**Fix:** remove.

</td>
<td align="left" valign="top">

**Test case:** **TC-002473** (BR1_TS5_TC9)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only (Network Token Data Response returned) → approved*<br><br>**File:** `TD-TC-002473.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002473.json, auth_only):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `041` (POS Authorization Only, Certegy (Formerly Telecredit) Check); **Account Number** = `872701971979550063965095` (24 digits); **Card Discretionary Block Data** = `530272312298384450439007511449…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024731`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T066873150A536903716522086480C527320` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Response check that cannot occur for this program.<br><br>**Corrected version.** Remove.

</td>
</tr>

<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**2 TCs** in **BR1** MasterCard Credit<br>TC-001838 to TC-001839<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Negative test breaks more than one rule)<br><br>🟠 **Still open from 02-12**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR1 – MasterCard Credit.<br><br>**Negative TCs that should break exactly one rule break several.**<br><br>TC-001838 (target: invalid Variable Information Indicator `AAA`) also sends Table `AAA` with Length `001` for 2 characters and changes Table 005 to `000`; TC-001839 (target: Variable Information one byte over 982) puts the 983 characters into **Table 005** (POS Entry Mode destroyed, Table 005 Length blank) and sends Segment 111 Length `1019` (4 digits; recalculated 1020; Element 84 allows 3 digits for Segment 111, p.406-407).<br><br>**2 TCs**.<br><br>**Prior run (02-12):** same defect (S18, 3 TCs) - still open.<br><br>**Fix:** mutate only the target field on a valid message; recompute lengths.

</td>
<td align="left" valign="top">

**Test case:** **TC-001839** (BR1_TS30_TC1)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Variable Information one byte over its documented maximum length → declined*<br><br>**File:** `TD-TC-001839.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001839.json):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `079`.** **Prompt Code** = `E` + `020` (Balance Inquiry, Credit); **Account Number** = `5120059711968081` (16 digits); **Card Discretionary Block Data** = `310420195359216` (15 chars); **Encrypted PIN Block** = (not sent); **Sequence Number** = `018391`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `1019`:**<br>• Table `005` = `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA…` ❌<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0847705314483410856196945944…` (999 characters); EMV Additional Information = `DIFADBN01UGC4Z72EYUI…` (984 chars).<br><br>**What is wrong.** Mutation also breaks Table 005, its length and the Segment 111 length.<br><br>**Corrected version.** Keep Table 005 = `071`; add a separate table carrying 983 characters; recompute lengths.

</td>
</tr>

<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**1 TC** in **BR4** ECA/TeleCheck Service Check<br>TC-002394<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Negative test expects approval)<br><br>🟡 **Present in 02-12 too, not reported before**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**TC-002394 "Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved" is labelled Negative but expects approval** (producer audit `H-NEG-APPROVE`, *"expects 0"*).<br><br>**Prior run (02-12):** same TC pattern, not reported.<br><br>**Fix:** polarity Positive (it checks the response when Table 028 is not sent).

</td>
<td align="left" valign="top">

**Test case:** **TC-002394** (BR1_TS1_TC18)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture without Use Unique ID (Universal Unique Identifier not returned) → approved*<br><br>**File:** `TD-TC-002394.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002394.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check); **Account Number** = `620449960574665582753227` (24 digits); **Card Discretionary Block Data** = `610377381588095540164375087949…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `023941`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T977790086A310262605792930154C855170` ; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Polarity and expected result contradict each other.<br><br>**Corrected version.** Polarity Positive.

</td>
</tr>

</tbody>
</table>
