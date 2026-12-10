# 11Brs AI validation - Latest Run - Unique Defects

Reshared AI Dev run after the Dev team's self-validation ("identified the gaps and fixed") - 11 BRs (`C:\Users\F5QGZOJ\Downloads\latest_11_br`, built 2026-12-08 12:13–12:29 UTC), **4,155 test cases**, **7,135 test-data files**, plus a new **Terminal & Host Operations** sub-package inside MasterCard Credit (128 TCs: 43 with host messages, 85 device-only checkpoints). Validated against **BUYPASS ATL105 2026-5** (MasterCard Fleet also against the Petroleum Industry Processing Specifications 2025-1).

**Previous run** = the first delivery of 08-12-2026 (`C:\Users\F5QGZOJ\Downloads\11_br`, built 2026-12-08, 2,801 TCs), reported in `11Brs AI validation - Unique Defects.md`. TC IDs were renumbered (`id_migration.csv` lists every TC as `added`), so TCs were matched by name.

This document lists only **test-data and test-design defects, each defect once**: when the same defect appears in several BRs, its row names those BRs and gives each BR's own counts. Coverage gaps, SME open items and execution-readiness items are not in the defect table. BRs are numbered BR1–BR11 as in the previous report; the new operations sub-package is shown as **BR1-OPS**.

## 1. Improvements (fixed since the previous run)

| Defect / item in the previous run (08-12) | Previous run | This run | Evidence |
| --- | --- | --- | --- |
| Wrong Card Type in Prompt Code (TeleCheck `041`, ESI `078`) | 291 | **0** ✅ | TeleCheck now sends `046` (ECA/TeleCheck Service), ESI `079` (Stored value) - Appendix E p.518/521 |
| EBT Data Segment (103) misused | 24 | **0** ✅ | no Segment 103 in the three EBT BRs |
| Keyed loyalty test sends track data | 21 | **0** ✅ | keyed loyalty legs send the 4-character expiry |
| Negative test expects approval (TeleCheck "without Use Unique ID") | 1 | **0** ✅ | TC removed |
| Totals Card Label / counts are placeholders | 392 (11 BRs) | 48 (3 BRs) 🟢 | real labels CC, FL, PR, DB, AO, ECA, EF, SV1–SV4 in 8 BRs; flows that cancel themselves correctly omit the category (§12.6 p.237) - see S.No 8 / 6 |
| Follow-on transaction sent without its original | 19 | 13 🟢 | fixed in ESI, InComm and Maestro |
| MICR Data not a MICR line | 33 | 3 🟢 | only the single-leg "support to confirm" TCs remain |
| Card-type coverage | one card type per BR | Appendix E variants 🟢 | EBT `073`/`074`, Maestro `011`/`012`/`013`, Valero `050`/`055` (Appendix E p.518-521); misapplied for EBT Cash Benefit - see S.No 14 |
| Terminal & host operations | not delivered | 128 TCs 🟢 | Totals date codes 111111/222222/333333/444444/555555/999999 (p.77-79), E-mail, Proprietary Data Load, TransArmor / CA key loads (`++` / `+*` Terminal IDs as p.417 requires), Table / Phone / Date-Time / Software / Moneris loads in the fixed download format (Information Byte `?`, p.190) |


## 2. Regressions and new defects (introduced in this run)

| S.No | Defect | Kind | BRs | TCs | Cause |
| ---: | --- | --- | --- | ---: | --- |
| 4 | Follow-on transactions resend the original's full card data | 🔴 Regression | BR1, BR2 | 272 | the rework copies the card fields of the original leg into every follow-on; the previous run sent Account Number + YYMM |
| 5 | Totals / E-mail requests sent without the Password | 🆕 New | BR1-OPS | 21 | new operations package (the same gap in the 11 BRs was already in the previous run) |
| 6 | Totals values break the totals rules | 🆕 New | BR1, BR2, BR3, BR8, BR9, BR10, BR11 | 99 | the new totals calculation (labels are now real, but values are wrong for these flows) |
| 7 | Follow-on POS Entry Mode stays 90 instead of 02 | 🔴 Regression | BR1, BR2, BR9 | 96 | the rework copies Table 005 of the original; the previous run sent `02x` |
| 12 | Negative test does not contain its negative condition | 🆕 New | BR1-OPS | 2 | new operations package |
| 13 | Void-of-Return precondition is 'any' | 🆕 New | BR5, BR6 | 2 | new stored-value negatives inherit the open void defect |
| 14 | EBT Cash Benefit card type used for Food-Stamp-only transactions | 🆕 New | BR8, BR10, BR11 | 108 | every EBT scenario is cloned for Card Types 073 and 074 |
| 22 | Proprietary Data Load has no Day-Close setup | 🆕 New | BR1-OPS | 10 | new operations package |


Defects that were already in the previous run but were **not reported** before are tagged 🟡 in sections 5 and 6 (S.No 5, 16).


## 3. Status of the BRs (this run)

| BR | Network / program | Folder | TCs (previous run) | Test-data files | Positive / Negative | Scenarios with TCs | TC status | Producer verification | Ready to run | TCs with a defect | Unique defects that apply (S.No) |
| --- | --- | --- | ---: | ---: | --- | --- | --- | --- | --- | ---: | --- |
| BR1 | MasterCard Credit | `mastercard_credit` | 585 (599) | 1028 | 382 / 203 | 102 of 170 | `pending_sme` 564, `blocked_verification` 21 | `PASS` 564, `REJECTED_FINAL` 21 | 0 of 585 | 313 (54%) | 3, 4, 5, 6, 7, 13, 16, 24 |
| BR2 | MasterCard Fleet | `mastercard_fleet` | 391 (371) | 606 | 304 / 87 | 85 of 177 | `blocked_verification` 391 | `REJECTED_FINAL` 391 | 0 of 391 | 271 (69%) | 1, 3, 4, 5, 6, 7, 9, 16, 18, 21 |
| BR3 | Valero Proprietary | `valero_proprietary` | 690 (344) | 1212 | 480 / 210 | 77 of 103 | `pending_sme` 662, `blocked_verification` 28 | `PASS` 662, `REJECTED_FINAL` 28 | 0 of 690 | 450 (65%) | 1, 3, 5, 6, 13, 16, 21 |
| BR4 | ECA/TeleCheck Service Check | `telecheck_check` | 109 (134) | 153 | 94 / 15 | 28 of 44 | `pending_sme` 105, `blocked_verification` 4 | `PASS` 105, `REJECTED_FINAL` 4 | 0 of 109 | 109 (100%) | 1, 5, 10, 11, 15, 18, 19, 20, 21, 23 |
| BR5 | InComm Stored Value | `incomm_stored_value` | 222 (238) | 375 | 172 / 50 | 72 of 152 | `pending_sme` 222 | `PASS` 222 | 0 of 222 | 222 (100%) | 1, 5, 8, 13, 15, 16, 18 |
| BR6 | ESI Loyalty (Canada) Stored Value | `esi_loyalty_canada_stored_value` | 215 (231) | 364 | 165 / 50 | 68 of 140 | `pending_sme` 215 | `PASS` 215 | 0 of 215 | 215 (100%) | 1, 5, 8, 13, 15, 16, 18 |
| BR7 | First Data Loyalty Solutions Loyalty | `fdls_loyalty` | 104 (92) | 172 | 80 / 24 | 20 of 36 | `blocked_verification` 104 | `REJECTED_FINAL` 104 | 0 of 104 | 85 (82%) | 1, 5, 8, 15, 17, 18, 21 |
| BR8 | A Toda Hora Banco Popular EBT | `atoda_ebt` | 282 (149) | 482 | 206 / 76 | 36 of 60 | `pending_sme` 266, `blocked_verification` 16 | `PASS` 266, `REJECTED_FINAL` 16 | 0 of 282 | 278 (99%) | 1, 2, 5, 6, 13, 14, 15, 16, 18, 21 |
| BR9 | Maestro Direct Debit | `maestro_debit` | 993 (345) | 1779 | 711 / 282 | 78 of 126 | `pending_sme` 921, `blocked_verification` 72 | `PASS` 921, `REJECTED_FINAL` 72 | 0 of 993 | 990 (100%) | 1, 2, 3, 4, 5, 6, 7, 13, 15, 16, 18 |
| BR10 | Transactive EBT (Texas) EBT | `transactive_ebt` | 282 (149) | 482 | 206 / 76 | 36 of 60 | `pending_sme` 266, `blocked_verification` 16 | `PASS` 266, `REJECTED_FINAL` 16 | 0 of 282 | 278 (99%) | 1, 2, 5, 6, 13, 14, 15, 16, 18, 21 |
| BR11 | Deluxe EBT | `deluxe_ebt` | 282 (149) | 482 | 206 / 76 | 36 of 60 | `pending_sme` 266, `blocked_verification` 16 | `PASS` 266, `REJECTED_FINAL` 16 | 0 of 282 | 278 (99%) | 1, 2, 5, 6, 13, 14, 15, 16, 18, 21 |
| BR1-OPS | Terminal & Host Operations (new sub-package inside BR1) | `mastercard_credit/terminal_and_host_operations` | 128 (-) | 45 | 94 / 34 | 9 of 9 | `requires_review` 80, `pending_sme` 40, `ready` 5, `blocked_verification` 2, `blocked_no_test_data` 1 | `NOT_APPLICABLE` 85, `PASS` 41, `REJECTED_FINAL` 2 | 5 of 128 (device-only) | 31 (24%) | 5, 12, 22 |


**Still no BR is executable:** 0 of 4,155 network TCs are `ready` (the only `ready` TCs are 5 device-only checkpoints of BR1-OPS). The producer still rejects whole BRs: MasterCard Fleet 391 of 391 and FDLS Loyalty 104 of 104 TCs are `REJECTED_FINAL`, as in the previous run. In BR1-OPS one TC (Communications Test) has no test data (`blocked_no_test_data`). These readiness items are not counted in the defect table.


**Why the TC count grew:** the rework generates every scenario once per Appendix E card type of the program - EBT ×2 (`073`, `074`), Maestro ×3 (`011`, `012`, `013`), Valero ×2 (`050`, `055`) - so every open defect of these BRs is multiplied as well.


**Held back for SME confirmation (seen in the test data, not counted as defects):**

- **Local Date and Local Time not sent** on the POS / CAT capture of an Authorization Only (and on Maestro cancellations / time-out reversals) - 649 TCs (BR1 79, BR2 72, BR3 106, BR5 28, BR6 28, BR9 336). Element 49 (p.388) says it *"is only sent in a POS and CAT Capture transaction"* and that the merchant *"should also send"* it on debit cancellations and time-out reversals; Segment 100 field 16 is conditional (p.225). Same in the previous run (348 TCs). *Question:* is it required on these captures?
- **Merchandise Return → Void of the return → Totals** keeps the category count `00001` - 64 TCs (BR1 8, BR3 14, BR8 8, BR9 18, BR10 8, BR11 8) - while "Purchase/Capture → Purchase Reversal → Totals" omits the category. §9.2 (p.72) does not state how a Void of a Merchandise Return changes the count. *Question:* expected count / amount after a voided return?
- **Time-out reversals of a `90` original** now send Table 005 `901` (the previous run sent `021`) - 27 TCs (BR1 7, BR2 5, BR9 15). Appendix J footnote 1 (p.638) names voids and completions. *Question:* do time-out reversals also use `02`?


## 4. Defects per BR

| BR | Network / program | TCs | Unique defects that apply (S.No) | Test data defects | Test design defects | Defects | TCs with a defect |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| BR1 | MasterCard Credit | 585 | 3, 4, 5, 6, 7, 13, 16, 24 | 5 | 3 | 8 | 313 (54%) |
| BR2 | MasterCard Fleet | 391 | 1, 3, 4, 5, 6, 7, 9, 16, 18, 21 | 7 | 3 | 10 | 271 (69%) |
| BR3 | Valero Proprietary | 690 | 1, 3, 5, 6, 13, 16, 21 | 4 | 3 | 7 | 450 (65%) |
| BR4 | ECA/TeleCheck Service Check | 109 | 1, 5, 10, 11, 15, 18, 19, 20, 21, 23 | 4 | 6 | 10 | 109 (100%) |
| BR5 | InComm Stored Value | 222 | 1, 5, 8, 13, 15, 16, 18 | 3 | 4 | 7 | 222 (100%) |
| BR6 | ESI Loyalty (Canada) Stored Value | 215 | 1, 5, 8, 13, 15, 16, 18 | 3 | 4 | 7 | 215 (100%) |
| BR7 | First Data Loyalty Solutions Loyalty | 104 | 1, 5, 8, 15, 17, 18, 21 | 3 | 4 | 7 | 85 (82%) |
| BR8 | A Toda Hora Banco Popular EBT | 282 | 1, 2, 5, 6, 13, 14, 15, 16, 18, 21 | 4 | 6 | 10 | 278 (99%) |
| BR9 | Maestro Direct Debit | 993 | 1, 2, 3, 4, 5, 6, 7, 13, 15, 16, 18 | 7 | 4 | 11 | 990 (100%) |
| BR10 | Transactive EBT (Texas) EBT | 282 | 1, 2, 5, 6, 13, 14, 15, 16, 18, 21 | 4 | 6 | 10 | 278 (99%) |
| BR11 | Deluxe EBT | 282 | 1, 2, 5, 6, 13, 14, 15, 16, 18, 21 | 4 | 6 | 10 | 278 (99%) |
| BR1-OPS | Terminal & Host Operations (new sub-package inside BR1) | 128 | 5, 12, 22 | 2 | 1 | 3 | 31 (24%) |
| **Total** |  | 4283 | 1–24 (unique) | 12 | 12 | 24 | 3,520 (82%) |


## 5. Unique defects across the run

**24 unique defects** (12 test data, 12 test design).

| S.No | Defect | Type | vs previous run (08-12) | Appears in | BRs | TCs |
| ---: | --- | --- | --- | --- | ---: | ---: |
| 1 | Provisional card data breaks the card layout | Test data | 🟠 Still open from previous run | BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 10 | 1775 |
| 2 | PIN block missing | Test data | 🟠 Still open from previous run | BR8, BR9, BR10, BR11 | 4 | 1758 |
| 3 | EMV chip data is a placeholder | Test data | 🟠 Still open from previous run | BR1, BR2, BR3, BR9 | 4 | 792 |
| 4 | Follow-on transactions resend the original's full card data | Test data | 🔴 Regression vs previous run (BR1, BR2); 🟠 Still open from previous run (BR9) | BR1, BR2, BR9 | 3 | 716 |
| 5 | Totals / E-mail requests sent without the Password | Test data | 🟡 Present in previous run too, not reported before (BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11); 🆕 New in this run (BR1-OPS) | BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR1-OPS | 12 | 620 |
| 6 | Totals values break the totals rules | Test data | 🆕 New in this run | BR1, BR2, BR3, BR8, BR9, BR10, BR11 | 7 | 99 |
| 7 | Follow-on POS Entry Mode stays 90 instead of 02 | Test data | 🔴 Regression vs previous run | BR1, BR2, BR9 | 3 | 96 |
| 8 | Totals category data are still placeholders | Test data | 🟢 Improved, still open | BR5, BR6, BR7 | 3 | 48 |
| 9 | Follow-on expiry kept in MMYY | Test data | 🟠 Still open from previous run | BR2 | 1 | 36 |
| 10 | Manually keyed check without driver's licence / check number | Test data | 🟠 Still open from previous run | BR4 | 1 | 25 |
| 11 | MICR data is not a MICR line | Test data | 🟢 Improved, still open | BR4 | 1 | 3 |
| 12 | Negative test does not contain its negative condition | Test data | 🆕 New in this run | BR1-OPS | 1 | 2 |
| 13 | Void-of-Return precondition is 'any' | Test design | 🟠 Still open from previous run (BR1, BR3, BR8, BR9, BR10, BR11); 🆕 New in this run (BR5, BR6) | BR1, BR3, BR5, BR6, BR8, BR9, BR10, BR11 | 8 | 322 |
| 14 | EBT Cash Benefit card type used for Food-Stamp-only transactions | Test design | 🆕 New in this run | BR8, BR10, BR11 | 3 | 108 |
| 15 | AVS / CVV option tests for a non-credit card | Test design | 🟠 Still open from previous run | BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 8 | 90 |
| 16 | Duplicate Time-out Reversal TCs | Test design | 🟡 Present in previous run too, not reported before | BR1, BR2, BR3, BR5, BR6, BR8, BR9, BR10, BR11 | 9 | 83 |
| 17 | Entry-mode variants are duplicates | Test design | 🟠 Still open from previous run | BR7 | 1 | 72 |
| 18 | Unsupported transaction generated as a positive | Test design | 🟠 Still open from previous run | BR2, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11 | 9 | 64 |
| 19 | Contactless / mobile entry modes for a paper check | Test design | 🟠 Still open from previous run | BR4 | 1 | 48 |
| 20 | Authorization Only generated for checks | Test design | 🟠 Still open from previous run | BR4 | 1 | 44 |
| 21 | Follow-on transaction sent without its original | Test design | 🟢 Improved, still open | BR2, BR3, BR4, BR7, BR8, BR10, BR11 | 7 | 13 |
| 22 | Proprietary Data Load has no Day-Close setup | Test design | 🆕 New in this run | BR1-OPS | 1 | 10 |
| 23 | Network Token response expected for a check | Test design | 🟠 Still open from previous run | BR4 | 1 | 4 |
| 24 | Negative test breaks more than one rule | Test design | 🟠 Still open from previous run | BR1 | 1 | 2 |


## 6. Unique defect table

Each defect appears once. The *Test cases* column lists, per BR, the number of TCs and the first TC ranges; the full list is in `BR11_Latest_Run_Validation_Evidence\Latest_11Brs_AI_validation_unique_defect_register.csv`. Tags compare with the previous run (08-12): 🔴 regression (worked before, broken now), 🆕 new, 🟠 still open, 🟡 present before but not reported, 🟢 improved but still open. ❌ marks the wrong value in the examples.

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

**1775 TCs in 10 BRs**<br>• **BR2** MasterCard Fleet: 41 TCs (TC-000714, TC-000721, …)<br>• **BR3** Valero Proprietary: 188 TCs (TC-001743 to TC-001754, TC-001757 to TC-001780, …)<br>• **BR4** ECA/TeleCheck Service Check: 109 TCs (TC-004384, TC-004386, …)<br>• **BR5** InComm Stored Value: 222 TCs (TC-003666 to TC-003677, TC-003679 to TC-003690, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 215 TCs (TC-004513 to TC-004524, TC-004526 to TC-004537, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 79 TCs (TC-003544 to TC-003548, TC-003551, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 148 TCs (TC-000325 to TC-000336, TC-000339 to TC-000362, …)<br>• **BR9** Maestro Direct Debit: 477 TCs (TC-002602 to TC-002649, TC-002653 to TC-002709, …)<br>• **BR10** Transactive EBT (Texas) EBT: 148 TCs (TC-004060 to TC-004071, TC-004074 to TC-004097, …)<br>• **BR11** Deluxe EBT: 148 TCs (TC-000001 to TC-000012, TC-000015 to TC-000038, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Provisional card data breaks the card layout)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**The stand-in (provisional) card values are still not in the card's own layout.**<br><br>The client card profiles are still missing, and the generator still fills **Account Number with 24 random digits** and **Card Discretionary Block Data with 51 random characters** (each element's maximum length). The delivery contract says awaited values are sent *"as a provisional value of the element's own layout"*. Depending on the card program this breaks these rules:<br><br>**1. Track 2 data longer than 37 characters on swiped / contactless-stripe legs.** **Element 12** (p.371): *"Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2."* Here 24 + `=` + 51 = 76 characters.<br>• **BR2** MasterCard Fleet – 41 TCs (previous run: 35)<br>• **BR3** Valero Proprietary – 188 TCs (previous run: 93)<br>• **BR4** ECA/TeleCheck Service Check – 59 TCs (previous run: 67)<br>• **BR5** InComm Stored Value – 114 TCs (previous run: 119)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 111 TCs (previous run: 116)<br>• **BR7** First Data Loyalty Solutions Loyalty – 79 TCs (previous run: 70)<br>• **BR8** A Toda Hora Banco Popular EBT – 148 TCs (previous run: 77)<br>• **BR9** Maestro Direct Debit – 477 TCs (previous run: 165)<br>• **BR10** Transactive EBT (Texas) EBT – 148 TCs (previous run: 77)<br>• **BR11** Deluxe EBT – 148 TCs (previous run: 77)<br><br>**2. Stored-value Account Number is 24 digits.** **Element 2** (p.364): *"Stored Value cards: The length of the Account Number should be 16 or 19 bytes."*<br>• **BR5** InComm Stored Value – 222 TCs (previous run: 238)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 215 TCs (previous run: 231)<br><br>**3. Check Account Number is a random 24-digit number - neither the MICR line nor a driver's licence, and not equal to the Segment 110 MICR Data.** **Element 2** (p.364-365): *"All MICR data (scanned or manually entered) up to 23 bytes are included in this field. This data must also be included in MICR Data (Element No. 122)"*.<br>• **BR4** ECA/TeleCheck Service Check – 109 TCs (previous run: 134)<br><br>(Follow-on legs that copy these values are reported in S.No 4.)<br><br>**Effect:** the messages are format-invalid before any client card arrives; positives cannot be approved and negatives cannot isolate their target rule.<br><br>**Previous run (08-12):** same defect (S.No 1 of the previous report). It grew with the new card-type variants: 1775 TCs now vs 1197 before.<br><br>**Fix:** use a layout-valid stand-in per program - 16/19-digit PAN with the program's IIN; `=` + YYMM + service code + discretionary data with PAN + `=` + CDBD ≤ 37; for checks the MICR line itself (≤ 23) equal to Segment 110 MICR Data.

</td>
<td align="left" valign="top">

**Test case:** **TC-003666** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-003666.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-003666.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `079` (POS Purchase/Capture, Stored value); **Account Number** = `616407697541349208556387` (24 digits) ❌; **Card Discretionary Block Data** = `954556586032156441652993951802…` (51 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `036661`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Account Number (24 digits) and Card Discretionary Block Data (51 characters) are random maximum-length strings: PAN + `=` + CDBD = 76 characters on a swiped leg (Track 2 maximum 37), and a stored-value Account Number must be 16 or 19 digits.<br><br>**Corrected version.** e.g. a 16- or 19-digit stand-in with the InComm IIN; CDBD = YYMM + service code + discretionary data, so PAN + `=` + CDBD ≤ 37.

</td>
</tr>

<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**1758 TCs in 4 BRs**<br>• **BR8** A Toda Hora Banco Popular EBT: 264 TCs (TC-000325 to TC-000336, TC-000339 to TC-000360, …)<br>• **BR9** Maestro Direct Debit: 966 TCs (TC-002461 to TC-002517, TC-002524 to TC-002532, …)<br>• **BR10** Transactive EBT (Texas) EBT: 264 TCs (TC-004060 to TC-004071, TC-004074 to TC-004095, …)<br>• **BR11** Deluxe EBT: 264 TCs (TC-000001 to TC-000012, TC-000015 to TC-000036, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(PIN block missing)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**PIN-debit and EBT transactions are still sent without an Encrypted PIN Block.**<br><br>**PIN debit** - §10.2.1.3 PIN Entry (p.96): *"All transactions—except the Purchase Reversal transaction—require PIN entry."*<br><br>**EBT** - §10.5.1.2 PIN Entry (p.112): *"All transactions—except the Food Stamp Electronic Voucher transaction, Food Stamp Reversal (Void) transaction, and Cash Benefit Reversal (Void) transaction—require PIN entry."*; §10.5.1.3: *"the store's device must prompt for the PIN regardless of Account Number entry mode"*.<br><br>Purchases, returns, authorizations and balance inquiries send `EncryptedPINBlockData` empty; only the "… on a POS terminal with online pin" variants carry a PIN block.<br><br>**Appears in 4 BRs:** BR8, BR9, BR10, BR11.<br>• **BR8** A Toda Hora Banco Popular EBT – 264 of 282 TCs (previous run: 131)<br>• **BR9** Maestro Direct Debit – 966 of 993 TCs (previous run: 334)<br>• **BR10** Transactive EBT (Texas) EBT – 264 of 282 TCs (previous run: 131)<br>• **BR11** Deluxe EBT – 264 of 282 TCs (previous run: 131)<br><br>**Effect:** the host must decline these as PIN-required; positives cannot be approved.<br><br>**Previous run (08-12):** same defect (S.No 2 of the previous report) - it doubled/tripled with the new card-type variants (073/074 for EBT, 011/012/013 for Maestro).<br><br>**Fix:** send a provisional KSN + PIN block on every PIN-required leg and list it under `awaiting_client_value`.

</td>
<td align="left" valign="top">

*Example from BR9 – Maestro Direct Debit*<br><br>**Test case:** **TC-002461** (BR1_TS1_TC4)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved [Card Type 011]*<br><br>**File:** `TD-TC-002461.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002461.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `371248789554378167851585` (24 digits); **Card Discretionary Block Data** = `914733602221481669147657955619…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `024611`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `3549894327272156129203340811…` (999 characters); EMV Additional Information = `79JKJS8XQOD3B02MVR8V…` (984 chars).<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required debit purchase.<br><br>**Corrected version.** Encrypted PIN Block = KSN + 16-hex PIN block (provisional until the client test PIN is supplied).<br><br>---<br><br>*Example from BR11 – Deluxe EBT*<br><br>**Test case:** **TC-000001** (BR1_TS1_TC1)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved [Card Type 073]*<br><br>**File:** `TD-TC-000001.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000001.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `965863133201713784960248` (24 digits); **Card Discretionary Block Data** = `176684998590161624863767038119…` (51 chars); **Encrypted PIN Block** = (not sent) ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000011`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** No Encrypted PIN Block on a PIN-required EBT purchase.<br><br>**Corrected version.** Encrypted PIN Block = KSN + 16-hex PIN block.

</td>
</tr>

<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**792 TCs in 4 BRs**<br>• **BR1** MasterCard Credit: 145 TCs (TC-001061 to TC-001067, TC-001069 to TC-001091, …)<br>• **BR2** MasterCard Fleet: 113 TCs (TC-000649 to TC-000655, TC-000657 to TC-000671, …)<br>• **BR3** Valero Proprietary: 180 TCs (TC-001661 to TC-001670, TC-001673 to TC-001694, …)<br>• **BR9** Maestro Direct Debit: 354 TCs (TC-002461 to TC-002520, TC-002524 to TC-002589, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(EMV chip data is a placeholder)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Every EMV request still carries a random 999-character placeholder instead of EMV chip data.**<br><br>**Element 190 EMV Chip Data** (p.478): *"EMV data elements include a series of TLV (Tag/Length/Value) combinations which are required for processing EMV transactions. All data elements must contain the exact values that were present on the card to terminal interface."* and *"the Application ID (AID) TLV (tag 9F06) or Dedicated File Name (tag 84) must be included"*.<br><br>`EMVChipData` = 999 decimal digits (odd length, no TLV, no AID), `EMVChipDataLength` = `999`, Segment 130 Length `2034`, `EMVAdditionalInformation` = 984 random characters; the sidecar still says *"fact_resolution.json is missing or invalid"* - a generator build error.<br><br>**Appears in 4 BRs:** BR1, BR2, BR3, BR9.<br>• **BR1** MasterCard Credit – 145 TCs (previous run: 143)<br>• **BR2** MasterCard Fleet – 113 TCs (previous run: 100)<br>• **BR3** Valero Proprietary – 180 TCs (previous run: 89)<br>• **BR9** Maestro Direct Debit – 354 TCs (previous run: 123)<br><br>**Effect:** every EMV positive is rejected at the chip-data layer and no EMV negative can isolate its target.<br><br>**Previous run (08-12):** same defect (S.No 3 of the previous report) - not fixed; Maestro and Valero grew with the card-type variants.<br><br>**Fix:** restore the EMV profile / `fact_resolution.json` in the build input and regenerate.

</td>
<td align="left" valign="top">

**Test case:** **TC-001061** (BR1_TS1_TC2)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved*<br><br>**File:** `TD-TC-001061.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001061.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit); **Account Number** = `5193551182961217` (16 digits); **Card Discretionary Block Data** = `300620102903748` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `010611`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0871109815773866829538915912…` (999 characters) ❌; EMV Additional Information = `XPXZRQBX814S3CAQ0ZNJ…` (984 chars).<br><br>**What is wrong.** EMV Chip Data is not EMV data (no TLV, no 9F06/84 AID, odd length).<br><br>**Corrected version.** BCD length prefix + TLV built from the EMV profile (9F26, 9F27, 9F10, 9F37, 9F36, 95, 9A, 9C, 9F02, 5F2A, 82, 9F1A, 9F33, 9F34, 9F35, 84/9F06).

</td>
</tr>

<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**716 TCs in 3 BRs**<br>• **BR1** MasterCard Credit: 158 TCs (TC-001064 to TC-001067, TC-001071 to TC-001073, …)<br>• **BR2** MasterCard Fleet: 114 TCs (TC-000652 to TC-000655, TC-000659 to TC-000661, …)<br>• **BR9** Maestro Direct Debit: 444 TCs (TC-002467 to TC-002478, TC-002491 to TC-002499, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on transactions resend the original's full card data)<br><br>🔴 **Regression vs previous run** (BR1, BR2)<br>🟠 **Still open from previous run** (BR9)

</td>
<td align="left" valign="top">

**Reversals, completions, cancellations, voids and time-out reversals now repeat the original's complete Card Discretionary Block Data, instead of only the Account Number and the 4-digit expiry (YYMM).**<br><br>**What the spec says.** §10.1.8.2 Track Support Requirements (p.94-95; it applies to *"all electronic credit (… MasterCard®, MasterCard® Fleet …) transactions"*): *"The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). No other Card Discretionary Data field follows the 4-digit Expiration Date. This scenario applies only to the following credit transactions: Credit Completions, Credit POS Purchase Reversals, Credit Time Out Reversals, Credit POS Cancellations, Credit Cancellations"*. §10.1.8.1: *"card data provided in an authorization or clearing transaction must not be the result of previously captured full card-read data"*. §10.2.5.2 (p.105) says the same for debit (Debit Completions, reversals, cancellations). For the fleet card, PIPS 2025-1 §7.1.11 (p.53): *"Card data provided in a follow-on transaction must be partial Track 2 Data"*.<br><br>**What this run sends.**<br>• **BR1** MasterCard Credit – 158 TCs - the follow-on repeats the 15-character discretionary data of the original (e.g. `310910119509889` instead of `3109`) (previous run: 0)<br>• **BR2** MasterCard Fleet – 114 TCs - the follow-on repeats the 20-character fleet track data of the original (5 "card issuer declines" completions send a 51-character placeholder) (previous run: 7)<br>• **BR9** Maestro Direct Debit – 444 TCs - the follow-on repeats the 51-character placeholder of the original (previous run: 145)<br><br>**Effect:** the follow-ons replay previously captured full card-read data, which §10.1.8.1 forbids for these transactions; the host may reject them, so a positive follow-on cannot be relied on to pass for the right reason.<br><br>**Previous run (08-12):** MasterCard Credit and MasterCard Fleet follow-ons were **correct** - Account Number + YYMM (e.g. TC-001283 sent `3201`). This is a regression introduced by the rework, which now copies the card fields of the original leg. Maestro follow-ons already repeated the placeholder (145 TCs, reported under S.No 1 of the previous report).<br><br>**Fix:** on every follow-on leg send Account Number + YYMM only (the first 4 characters of the original's expiry), as the previous run did.

</td>
<td align="left" valign="top">

**Test case:** **TC-001121** (BR1_TS3_TC13)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved*<br><br>**Files:** `TD-TC-001121.step1.purchase.json`, `TD-TC-001121.step2.reversal.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001121.step1.purchase.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit); **Account Number** = `5107009076295627` (16 digits); **Card Discretionary Block Data** = `310910119509889` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `011211`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**Step 2 (TD-TC-001121.step2.reversal.json, reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `089`.** **Prompt Code** = `8` + `020` (Purchase reversal, Credit); **Account Number** = `5107009076295627` (16 digits); **Card Discretionary Block Data** = `310910119509889` (15 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `011211`; **Approval Number** = `D8ISAW`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data ❌ (see S.No 7)<br>• Table `031` = `12`<br><br>**What is wrong.** The Purchase Reversal repeats the original's full Card Discretionary Block Data (15 characters). In the previous run the same test (TC-001283) sent only the expiry `3201`.<br><br>**Corrected version.** Card Discretionary Block Data = `3109` (the YYMM of the original only).

</td>
</tr>

<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**620 TCs in 12 BRs**<br>• **BR1** MasterCard Credit: 74 TCs (TC-001078 to TC-001079, TC-001101 to TC-001102, …)<br>• **BR2** MasterCard Fleet: 35 TCs (TC-000666 to TC-000667, TC-000690 to TC-000691, …)<br>• **BR3** Valero Proprietary: 102 TCs (TC-001689 to TC-001692, TC-001729 to TC-001732, …)<br>• **BR4** ECA/TeleCheck Service Check: 12 TCs (TC-004392, TC-004414, …)<br>• **BR5** InComm Stored Value: 52 TCs (TC-003676 to TC-003677, TC-003689 to TC-003690, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 48 TCs (TC-004523 to TC-004524, TC-004536 to TC-004537, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 12 TCs (TC-003560 to TC-003561, TC-003589 to TC-003590, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 40 TCs (TC-000357 to TC-000360, TC-000409 to TC-000412, …)<br>• **BR9** Maestro Direct Debit: 144 TCs (TC-002512 to TC-002517, TC-002581 to TC-002586, …)<br>• **BR10** Transactive EBT (Texas) EBT: 40 TCs (TC-004092 to TC-004095, TC-004144 to TC-004147, …)<br>• **BR11** Deluxe EBT: 40 TCs (TC-000033 to TC-000036, TC-000085 to TC-000088, …)<br>• **BR1-OPS** Terminal & Host Operations (new sub-package inside BR1): 21 TCs (TC-004017 to TC-004037)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals / E-mail requests sent without the Password)<br><br>🟡 **Present in previous run too, not reported before** (BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11)<br>🆕 **New in this run** (BR1-OPS)

</td>
<td align="left" valign="top">

**Every Totals Request (and every Electronic Mail Request of the new operations package) is sent with an empty Password.**<br><br>**What the spec says.** In the segment tables the Password is marked **C** - Segment 105 field 7 (p.235), Segment 109 field 8 (p.240). **C does not mean optional:** p.165 defines it only as *"C indicates a data element is conditional in the message"* and refers to chapter 13 for the details, and chapter 13 states the condition - **Element 65 Password** (p.396): *"Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS."* - *"Default password: 123456."* Every Totals Request and E-mail Request meets that condition. §9.3 Host Totals (p.77) says the same: *"When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load."* BUYPASS even downloads the password to the device as a **Required** field - Date and Time Load Response field 6 (p.196): *"Identifies the device password used for requesting host totals, etc. Source: Host"*.<br><br>**What this run sends.** `Password` = empty in all of them; the sidecar marks it *"omitted by composer (inclusion profile / R-O-C entry)"* - the composer reads the "C" entry as "optional" and drops the field.<br><br>**Appears in 12 BRs:** BR1, BR2, BR3, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11, BR1-OPS.<br>• **BR1** MasterCard Credit – 74 TCs (previous run: 74)<br>• **BR2** MasterCard Fleet – 35 TCs (previous run: 35)<br>• **BR3** Valero Proprietary – 102 TCs (previous run: 51)<br>• **BR4** ECA/TeleCheck Service Check – 12 TCs (previous run: 12)<br>• **BR5** InComm Stored Value – 52 TCs (previous run: 52)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 48 TCs (previous run: 48)<br>• **BR7** First Data Loyalty Solutions Loyalty – 12 TCs (previous run: 12)<br>• **BR8** A Toda Hora Banco Popular EBT – 40 TCs (previous run: 20)<br>• **BR9** Maestro Direct Debit – 144 TCs (previous run: 48)<br>• **BR10** Transactive EBT (Texas) EBT – 40 TCs (previous run: 20)<br>• **BR11** Deluxe EBT – 40 TCs (previous run: 20)<br>• **BR1-OPS** Terminal & Host Operations (new sub-package inside BR1) – 21 TCs (Totals, Totals with Proprietary Data and E-mail requests) (previous run: 0)<br><br>**Effect:** the host matches the password against the merchant profile (Element 101 lists the host display message `PASSWORD_ERR_5A_` among its examples, p.416), so these requests are expected to be declined - every "…, then Totals Request (totals include it) → approved" TC fails for a reason that has nothing to do with its objective. TC-004025 ("password that does not match the merchant profile → declined", S.No 12) cannot test anything because no TC sends a password at all.<br><br>**Previous run (08-12):** the same 392 Totals TCs had no Password - not reported before.<br><br>**Fix:** send the test merchant's configured end-of-day password in every Totals / E-mail request (`123456` if the profile uses the default; Element 65 right-aligns shorter passwords with spaces); only TC-004025 sends a different, non-empty one.

</td>
<td align="left" valign="top">

**Test case:** **TC-001129** (BR1_TS3_TC21)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-001129.step1.purchase.json`, `TD-TC-001129.step2.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 2 (TD-TC-001129.step2.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; **Password** = (not sent) ❌; **Totals Date** = `111111` (shift totals, read only); Grand Total `00001500`; **Card Label** = `CC  `; Card Type Total Count `00001`; Card Type Total Amount `00001500`.<br><br>**What is wrong.** Totals Request without the Password. Field 7 is "C", but the condition Element 65 gives ("required for totals request") is met by every Totals Request.<br><br>**Corrected version.** Password = the test merchant's end-of-day password (`123456` if the profile uses the default).

</td>
</tr>

<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**99 TCs in 7 BRs**<br>• **BR1** MasterCard Credit: 10 TCs (TC-001294, TC-001312, …)<br>• **BR2** MasterCard Fleet: 7 TCs (TC-000845, TC-000858, …)<br>• **BR3** Valero Proprietary: 16 TCs (TC-001997 to TC-001998, TC-002023 to TC-002024, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 16 TCs (TC-000360, TC-000412, …)<br>• **BR9** Maestro Direct Debit: 18 TCs (TC-002887 to TC-002889, TC-002947 to TC-002949, …)<br>• **BR10** Transactive EBT (Texas) EBT: 16 TCs (TC-004095, TC-004147, …)<br>• **BR11** Deluxe EBT: 16 TCs (TC-000036, TC-000088, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals values break the totals rules)<br><br>🆕 **New in this run**

</td>
<td align="left" valign="top">

**The Totals Requests now carry real Card Labels, but in two kinds of flows the label or the amount does not follow the spec's totals rules.**<br><br>**What the spec says.** §9.2 Local Totals (p.71-72): *"A Purchase/Capture increases the count and dollar amount of the corresponding category as well as the grand total."*; the categories include *"EF Electronic benefits transfer—Food stamps"* and *"EC Electronic benefits transfer—Cash benefit"* (also §12.6, p.237).<br><br>**1. EBT Cash Benefit (Card Type 074) totals are labelled `EF` (Food Stamp) instead of `EC`.**<br>• **BR8** A Toda Hora Banco Popular EBT – 16 TCs<br>• **BR10** Transactive EBT (Texas) EBT – 16 TCs<br>• **BR11** Deluxe EBT – 16 TCs<br><br>**2. Authorization Only → Purchase/Capture → Totals: the category amount and the Grand Total are `00000000` although the $15.00 capture is expected to be approved** (a plain "Purchase/Capture, then Totals" TC of the same BR correctly sends `00001500`).<br>• **BR1** MasterCard Credit – 10 TCs<br>• **BR2** MasterCard Fleet – 7 TCs<br>• **BR3** Valero Proprietary – 16 TCs<br>• **BR9** Maestro Direct Debit – 18 TCs<br>(The 4 TeleCheck TCs of this kind are not counted here - the check Authorization Only family is itself a defect, S.No 20.)<br><br>**Effect:** the "(totals include it)" check compares against wrong expected totals; a correct device would be reported OUT OF BALANCE.<br><br>**Previous run (08-12):** all labels/counts were random placeholders, so these rules could not be evaluated - the new totals calculation is wrong for these flows.<br><br>**Fix:** label by the card type of the totalled leg (073 → `EF`, 074 → `EC`); add the captured amount to the category amount and the Grand Total.

</td>
<td align="left" valign="top">

*Example 1 from BR1 – MasterCard Credit (rule 2)*<br><br>**Test case:** **TC-001328** (BR1_TS13_TC12)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-001328.step1.auth-only.json`, `TD-TC-001328.step2.completion.json`, `TD-TC-001328.step3.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 3 (TD-TC-001328.step3.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; **Password** = (not sent); **Totals Date** = `111111` (shift totals, read only); Grand Total `00000000` ❌; **Card Label** = `CC  `; Card Type Total Count `00001`; Card Type Total Amount `00000000` ❌.<br><br>**What is wrong.** After an approved $15.00 capture the CC category amount and the Grand Total are `00000000`.<br><br>**Corrected version.** CC count `00001`, amount `00001500`, Grand Total `00001500`.<br><br>---<br><br>*Example 2 from BR11 – Deluxe EBT (rule 1)*<br><br>**Test case:** **TC-000036** (BR1_TS1_TC34)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved [Card Type 074]*<br><br>**Files:** `TD-TC-000036.step1.purchase.json`, `TD-TC-000036.step2.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 2 (TD-TC-000036.step2.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; **Password** = (not sent); **Totals Date** = `111111` (shift totals, read only); Grand Total `00001500`; **Card Label** = `EF  ` ❌; Card Type Total Count `00001`; Card Type Total Amount `00001500`.<br><br>**What is wrong.** A Card Type 074 (cash benefit) purchase is totalled under `EF` (food stamps).<br><br>**Corrected version.** Card Label = `EC  `.

</td>
</tr>

<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**96 TCs in 3 BRs**<br>• **BR1** MasterCard Credit: 23 TCs (TC-001111 to TC-001112, TC-001121, …)<br>• **BR2** MasterCard Fleet: 16 TCs (TC-000701 to TC-000702, TC-000711, …)<br>• **BR9** Maestro Direct Debit: 57 TCs (TC-002608 to TC-002613, TC-002620 to TC-002622, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on POS Entry Mode stays 90 instead of 02)<br><br>🔴 **Regression vs previous run**

</td>
<td align="left" valign="top">

**Follow-ons of a magnetic-stripe original (POS Entry Mode `90`) now also send `90`; the spec requires `02`.**<br><br>**What the spec says.** **Appendix J, footnote 1** (p.638): *"previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS. These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used."*<br><br>**What this run sends.** Table 005 = `901` on the reversal, completion, cancellation and void of every `90` original. (Time-out reversals of `90` originals changed the same way; the footnote names voids and completions only, so they are not counted here - see the SME note in section 3.)<br><br>**Appears in 3 BRs:** BR1, BR2, BR9.<br>• **BR1** MasterCard Credit – 23 TCs, of which 10 are negatives that now break a second rule besides their target (previous run: 0)<br>• **BR2** MasterCard Fleet – 16 TCs, of which 6 are negatives that now break a second rule besides their target (previous run: 0)<br>• **BR9** Maestro Direct Debit – 57 TCs, of which 27 are negatives that now break a second rule besides their target (previous run: 0)<br><br>**Effect:** positives send an entry mode the spec does not allow for these follow-ons; negatives (e.g. "… with Sequence Number different from the original → declined") can be declined for the wrong reason.<br><br>**Previous run (08-12):** **correct** - the same follow-ons sent `021` (e.g. Maestro TC-000069, MasterCard Credit TC-001283). Regression introduced by the rework, which now copies Table 005 of the original.<br><br>**Fix:** Table 005 = `02` + terminal capability (e.g. `021`) on follow-ons of a `90` original; keep the original's code for all other entry modes.

</td>
<td align="left" valign="top">

**Test case:** **TC-002620** (BR1_TS3_TC19)<br><br>**Name:** *BUYPASS ATL105 Maestro Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved [Card Type 011]*<br><br>**Files:** `TD-TC-002620.step1.purchase.json`, `TD-TC-002620.step2.reversal.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-002620.step1.purchase.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `011` (POS Purchase/Capture, Debit checking); **Account Number** = `123159330522076084091507` (24 digits); **Card Discretionary Block Data** = `477276648762071195286554729603…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `026201`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**Step 2 (TD-TC-002620.step2.reversal.json, reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `133`.** **Prompt Code** = `8` + `011` (Purchase reversal, Debit checking); **Account Number** = `123159330522076084091507` (24 digits); **Card Discretionary Block Data** = `477276648762071195286554729603…` (51 chars) ❌ (see S.No 4); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `026201`; **Approval Number** = `Z1M3R5`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data ❌<br>• Table `031` = `12`<br><br>**What is wrong.** The Purchase Reversal of a magnetic-stripe (`90`) purchase sends Table 005 `901`. In the previous run the same test (TC-000069) sent `021`.<br><br>**Corrected version.** Table 005 = `021` on step 2.

</td>
</tr>

<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**48 TCs in 3 BRs**<br>• **BR5** InComm Stored Value: 20 TCs (TC-003732 to TC-003734, TC-003754 to TC-003756, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 16 TCs (TC-004579 to TC-004581, TC-004602 to TC-004604, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 12 TCs (TC-003560 to TC-003561, TC-003589 to TC-003590, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Totals category data are still placeholders)<br><br>🟢 **Improved, still open**

</td>
<td align="left" valign="top">

**In the stored-value and loyalty BRs the Totals Request still sends a random 4-digit Card Label with count `00001` and amount `00000000`.**<br><br>**What the spec says.** §12.6 (p.237) and Element 13: the Card Label is one of CC, TE, DS, AO, DB, FL, CS, PR, CK, EF, EC, SV1–SV4, ECA, EWIC, EK; §9.2 (p.71-72) gives the bucket per transaction (Authorization Only → `AO`; stored-value Purchase/Return → `SV2`; Activate/Deactivate → `SV1`; Replace → `SV3`; Recharge → `SV4`).<br><br>**What this run sends.** e.g. Card Label `7719`, count `00001`, amount `00000000`; sidecar *"CARD_LABEL_MISSING: no card label is configured for this exact context"*. Affected flows: Authorization Only, Authorization Only → Cancellation / → Purchase, Balance Inquiry, Account Verification (stored value) and Purchase, Purchase → Reversal, Loyalty Advice (loyalty).<br><br>**Appears in 3 BRs:** BR5, BR6, BR7.<br>• **BR5** InComm Stored Value – 20 TCs (previous run: 52)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 16 TCs (previous run: 48)<br>• **BR7** First Data Loyalty Solutions Loyalty – 12 TCs (previous run: 12)<br><br>**Previous run (08-12):** all 392 Totals TCs of the 11 BRs had placeholders - now fixed in 8 BRs and for the other flows of these 3 BRs (SV1–SV4 are real).<br><br>**Fix:** configure the missing contexts (AO for Authorization Only; SV2 with the amount for Authorization Only → Purchase; no category when nothing is left to total; loyalty → the payment card's bucket).

</td>
<td align="left" valign="top">

**Test case:** **TC-003734** (BR1_TS5_TC16)<br><br>**Name:** *BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved*<br><br>**Files:** `TD-TC-003734.step1.auth-only.json`, `TD-TC-003734.step2.totals.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 2 (TD-TC-003734.step2.totals.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `101`.** Prompt Code `990`; **Password** = (not sent); **Totals Date** = `111111` (shift totals, read only); Grand Total `00000000`; **Card Label** = `3288` ❌; Card Type Total Count `00001`; Card Type Total Amount `00000000`.<br><br>**What is wrong.** Card Label is a random number, not an Element 13 code.<br><br>**Corrected version.** Card Label = `AO  ` (Authorization Only bucket), count `00001`, amount `00001500`, Grand Total `00000000` (AO is excluded from the grand total, p.72).

</td>
</tr>

<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**36 TCs** in **BR2** MasterCard Fleet<br>TC-000767 to TC-000770<br>TC-000774 to TC-000776<br>TC-000778 to TC-000781<br>TC-000792 to TC-000795<br>TC-000798 to TC-000800<br>TC-000802 to TC-000805<br>TC-000884 to TC-000889<br>TC-000891<br>TC-000894 to TC-000899<br>TC-000901<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on expiry kept in MMYY)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR2 – MasterCard Fleet.<br><br>**Follow-ons of a keyed MasterCard Fleet original repeat the keyed expiry in MMYY instead of YYMM.**<br><br>§10.1.8.2 (p.94-95) and PIPS 2025-1 §7.1.11 (p.53): follow-ons send Account Number `=` expiry in **YYMM** storage format. The keyed original carries the expiry as entered (MMYY), and the follow-on copies it unchanged (e.g. `0231`, which read as YYMM is month 31).<br><br>**36 TCs** (previous run: 32).<br><br>**Previous run (08-12):** same defect (S.No 7 of the previous report) - still open.<br><br>**Fix:** convert MMYY to YYMM on follow-ons (e.g. `0231` → `3102`).

</td>
<td align="left" valign="top">

**Test case:** **TC-000774** (BR1_TS5_TC9)<br><br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved*<br><br>**Files:** `TD-TC-000774.step1.purchase.json`, `TD-TC-000774.step2.reversal.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-000774.step1.purchase.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `072`.** **Prompt Code** = `0` + `080` (POS Purchase/Capture, MasterCard fleet); **Account Number** = `5560925944453306` (16 digits); **Card Discretionary Block Data** = `1230` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `007741`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 2 (TD-TC-000774.step2.reversal.json, reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111).<br>**Segment 100, Length `078`.** **Prompt Code** = `8` + `080` (Purchase reversal, MasterCard fleet); **Account Number** = `5560925944453306` (16 digits); **Card Discretionary Block Data** = `1230` (4 chars) ❌; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `007741`; **Approval Number** = `A8ZB2N`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 102, Length `029`.** Product `400`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br>**Segment 101 (Fleet), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**What is wrong.** The reversal repeats the keyed expiry `1230` (MMYY = 12/2030); read in the YYMM storage format it means year 2012, month 30.<br><br>**Corrected version.** Follow-on CDBD = `3012` (YYMM).

</td>
</tr>

<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**25 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-004423<br>TC-004427 to TC-004431<br>TC-004433 to TC-004434<br>TC-004436<br>TC-004471 to TC-004479<br>TC-004493<br>TC-004497<br>TC-004501<br>TC-004505<br>TC-004509<br>TC-004511 to TC-004512<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Manually keyed check without driver's licence / check number)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**Manually keyed check requests omit the driver's licence, state code and check number.**<br><br>**§10.8.1.2** (p.132): *"The following check processors require driver's license data and the alphabetical State Code … for check processing when manual data entry is used: • SCAN (ETC) • ECA/ TeleCheck® service"*; **§12.9** Check Number (p.244): *"Required for manually keyed check data."*<br><br>**25 TCs** send Table 005 = `01x` with Driver's License, State Code and Check Number empty (previous run: 30).<br><br>**Previous run (08-12):** same defect (S.No 8 of the previous report) - still open.<br><br>**Fix:** fill Driver's License, State Code and Check Number on keyed checks.

</td>
<td align="left" valign="top">

**Test case:** **TC-004423** (BR1_TS3_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved*<br><br>**File:** `TD-TC-004423.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004423.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `080`.** **Prompt Code** = `0` + `046` (POS Purchase/Capture, ECA/TeleCheck Service); **Account Number** = `516211074456297998935891` (24 digits); **Card Discretionary Block Data** = `0427` (4 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `044231`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `011` → 01 = Manual/keyed<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T404892114A468910884653053055C934619`; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Driver's License, State Code and Check Number are empty on a keyed check.<br><br>**Corrected version.** Driver's License + State Code + Check Number filled (provisional until the client supplies them).

</td>
</tr>

<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**3 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-004404 to TC-004406<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(MICR data is not a MICR line)<br><br>🟢 **Improved, still open**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**MICR Data in Segment 110 is random characters, not a MICR line.**<br><br>§12.9 (p.242-243): MICR readers send a *"Full MICR Line – TAC Format"* (`T999999999A999999999999999999C999999`) or *"RAW TOAD"* (`T123456780T0301 123D456D7O`).<br><br>**3 TCs** (previous run: 33) - all are single-leg "(support to confirm)" follow-ons.<br><br>**Previous run (08-12):** same defect (S.No 6) - improved, still open.<br><br>**Fix:** a TAC or TOAD MICR line consistent with the Account Number.

</td>
<td align="left" valign="top">

**Test case:** **TC-004404** (BR1_TS1_TC17)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-004404.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004404.json, reversal):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `8` + `046` (Purchase reversal, ECA/TeleCheck Service); **Account Number** = `227958890002287033388069` (24 digits); **Card Discretionary Block Data** = `052938205492286882543803128677…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `044041`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `112`.** **MICR Data** = `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8` ❌; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** MICR Data is not in TAC or TOAD format.<br><br>**Corrected version.** A TAC/TOAD MICR line.

</td>
</tr>

<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**2 TCs** in **BR1-OPS** Terminal & Host Operations (new sub-package inside BR1)<br>TC-004024 to TC-004025<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test data defect**<br>(Negative test does not contain its negative condition)<br><br>🆕 **New in this run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR1-OPS – Terminal & Host Operations (new sub-package inside BR1).<br><br>**Two Totals negatives of the new operations package are delivered without the condition they test.**<br><br>The TC definitions name the condition only as a client input (open items *"A settlement date with activity older than the third most recent one (client test merchant history)"* and *"The test merchant's end-of-day password (to send a different one)"*), but the delivered test data neither applies it nor marks it as a value to be substituted:<br><br>• **TC-004024** "Totals for a date before the third most recent date with activity → declined" sends Totals Date `111111`, which §9.3.1 (p.77) defines as *"shift totals as read only"* - a valid request. The sidecar marks the value `client_supplied` (final), not provisional. The negative needs an `MMDDYY` settlement date older than the third most recent business day (§9.3.2.1, p.78).<br>• **TC-004025** "Totals with an end-of-day password that does not match the merchant profile → declined" sends an empty Password (the sidecar says *"omitted by composer"*), not a wrong one (Element 65, p.396).<br><br>**Effect:** run as delivered, TC-004024 requests valid shift totals and will be approved (false fail); TC-004025 cannot prove the password check.<br><br>**Previous run (08-12):** the operations package did not exist.<br><br>**Fix:** bind the fixtures - TC-004024: Totals Date = an `MMDDYY` date older than the third most recent business day; TC-004025: a non-empty Password different from the merchant profile's - or mark both as `awaiting_client_value` so the harness substitutes them.

</td>
<td align="left" valign="top">

**Test case:** **TC-004024** (BROP_TS2_TC8)<br><br>**Name:** *BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals for a date before the third most recent date with activity → declined*<br><br>**File:** `TD-TC-004024.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004024.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `084`.** Prompt Code `990`; **Password** = (not sent); **Totals Date** = `111111` (shift totals, read only) ❌; Grand Total `00000000`; no category totals (no card label / count / amount).<br><br>**What is wrong.** Totals Date `111111` requests shift totals, not an old settlement date.<br><br>**Corrected version.** Totals Date = `MMDDYY` older than the third most recent business day (e.g. `110226`).<br><br>---<br><br>**Test case:** **TC-004025** (BROP_TS2_TC9)<br><br>**Name:** *BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Totals Request: Totals with an end-of-day password that does not match the merchant profile → declined*<br><br>**File:** `TD-TC-004025.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004025.json, totals):** **Message.** `Totals Request`, version `ATL105`, **Number of Segments** = `01` (Segments 105).<br>**Segment 105 (Totals), Length `084`.** Prompt Code `990`; **Password** = (not sent) ❌; **Totals Date** = `333333` (current business day, read only); Grand Total `00000000`; no category totals (no card label / count / amount).<br><br>**What is wrong.** No Password is sent, so the mismatch cannot be tested.<br><br>**Corrected version.** Password = e.g. `999999` (≠ the merchant profile password).

</td>
</tr>

<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**322 TCs in 8 BRs**<br>• **BR1** MasterCard Credit: 40 TCs (TC-001450 to TC-001454, TC-001459 to TC-001463, …)<br>• **BR3** Valero Proprietary: 70 TCs (TC-002165 to TC-002174, TC-002183 to TC-002192, …)<br>• **BR5** InComm Stored Value: 1 TC (TC-003806)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 1 TC (TC-004654)<br>• **BR8** A Toda Hora Banco Popular EBT: 40 TCs (TC-000511 to TC-000520, TC-000527 to TC-000536, …)<br>• **BR9** Maestro Direct Debit: 90 TCs (TC-003169 to TC-003183, TC-003196 to TC-003210, …)<br>• **BR10** Transactive EBT (Texas) EBT: 40 TCs (TC-004246 to TC-004255, TC-004262 to TC-004271, …)<br>• **BR11** Deluxe EBT: 40 TCs (TC-000187 to TC-000196, TC-000203 to TC-000212, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Void-of-Return precondition is 'any')<br><br>🟠 **Still open from previous run** (BR1, BR3, BR8, BR9, BR10, BR11)<br>🆕 **New in this run** (BR5, BR6)

</td>
<td align="left" valign="top">

**The Void of a Merchandise Return runs whatever the return's outcome, although it needs the return's approval number.**<br><br>**Element 5** (p.368): Approval Number *"Required on reversals for matching information to the original purchase"*. The delivery contract: a step *"states the outcome that step must have ended with (requires_prior_outcome …)"* and the run is INCONCLUSIVE when it does not hold.<br><br>The void legs link `<ApprovalNumber from step 1 response>` but declare `requires_prior_outcome = any` (basis *"the spec states no outcome this step needs from the one it follows"*). If the return is declined the void is still sent - a negative can then pass for the wrong reason and a positive fails for the wrong reason.<br><br>**Appears in 8 BRs:** BR1, BR3, BR5, BR6, BR8, BR9, BR10, BR11.<br>• **BR1** MasterCard Credit – 40 TCs (previous run: 40)<br>• **BR3** Valero Proprietary – 70 TCs (previous run: 35)<br>• **BR5** InComm Stored Value – 1 TC (previous run: 0)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 1 TC (previous run: 0)<br>• **BR8** A Toda Hora Banco Popular EBT – 40 TCs (previous run: 20)<br>• **BR9** Maestro Direct Debit – 90 TCs (previous run: 30)<br>• **BR10** Transactive EBT (Texas) EBT – 40 TCs (previous run: 20)<br>• **BR11** Deluxe EBT – 40 TCs (previous run: 20)<br><br>**Previous run (08-12):** same defect (S.No 11 of the previous report, 165 TCs) - not fixed; it doubled with the card-type variants, and the new stored-value negatives "Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined" (ESI, InComm) inherit it.<br><br>**Fix:** `requires_prior_outcome = approved` (basis: the return's Approval Number) on every Void of a Merchandise Return; the second void of the "x2" TCs requires the first void to be approved.

</td>
<td align="left" valign="top">

**Test case:** **TC-001452** (BR1_TS21_TC4)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br><br>**Files:** `TD-TC-001452.step1.return.json`, `TD-TC-001452.step2.void-return.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001452.step1.return.json, return):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `7` + `020` (Merchandise return, Credit); **Account Number** = `5149718265216034` (16 digits); **Card Discretionary Block Data** = `300720181048373` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `014521`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `4710077722359232126268420320…` (999 characters); EMV Additional Information = `QCXUPV1XKL2QZ2JQD8EN…` (984 chars).<br><br>**Step 2 (TD-TC-001452.step2.void-return.json, void_return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `089`.** **Prompt Code** = `U` + `020` (Void of a Merchandise Return, Credit); **Account Number** = `5149718265216034` (16 digits); **Card Discretionary Block Data** = `300720181048373` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `014521`; **Approval Number** = `O1BUQA`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** Step 2 links the return's Approval Number but its precondition is `any` (no basis), so it runs even when step 1 is declined.<br><br>**Corrected version.** `requires_prior_outcome: approved` on step 2 (basis: the Approval Number of the return).

</td>
</tr>

<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**108 TCs in 3 BRs**<br>• **BR8** A Toda Hora Banco Popular EBT: 36 TCs (TC-000510, TC-000512, …)<br>• **BR10** Transactive EBT (Texas) EBT: 36 TCs (TC-004245, TC-004247, …)<br>• **BR11** Deluxe EBT: 36 TCs (TC-000186, TC-000188, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(EBT Cash Benefit card type used for Food-Stamp-only transactions)<br><br>🆕 **New in this run**

</td>
<td align="left" valign="top">

**Every EBT scenario is now generated twice - Card Type `073` (food stamps) and `074` (cash benefits) - including the Merchandise Return and Void of a Merchandise Return flows, which exist only for food stamps.**<br><br>**What the spec says.** §10.5.3 Supported Transaction Types (p.114): *"Food Stamp Purchase • Food Stamp Reversal (Void) • Food Stamp Return • Cash Benefit Purchase • Cash Benefit Reversal (Void) • Food Stamp Balance Inquiry • Food Stamp Electronic Voucher • Cash Benefit Purchase with Cash Back • Cash Benefit Balance Inquiry • Time-out Reversal • Food Stamp Void of a Merchandise Return"* - there is no Cash Benefit Return and no Cash Benefit Void of a Merchandise Return.<br><br>**What this run generates.** Prompt Code `7074` (Merchandise Return, EBT cash benefits) and `U074` (Void of a Merchandise Return, cash benefits) as positives "→ approved" (24 per BR, incl. totals flows) and as negatives built on them (12 per BR).<br><br>**Appears in 3 BRs:** BR8, BR10, BR11.<br>• **BR8** A Toda Hora Banco Popular EBT – 36 TCs<br>• **BR10** Transactive EBT (Texas) EBT – 36 TCs<br>• **BR11** Deluxe EBT – 36 TCs<br><br>**Effect:** the positives test transactions the program does not support; the negatives cannot isolate their target because the base transaction is itself unsupported.<br><br>**Previous run (08-12):** no card-type variants (only `073`) - new with the variants added in this run. The variants are otherwise valid Appendix E codes (p.519).<br><br>**Fix:** generate Return / Void of a Merchandise Return only for `073`; for `074` keep Purchase, Reversal (Void), Balance Inquiry, Time-out Reversal and add Purchase with Cash Back.

</td>
<td align="left" valign="top">

**Test case:** **TC-000186** (BR1_TS5_TC2)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved [Card Type 074]*<br><br>**File:** `TD-TC-000186.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000186.json, return):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `7` + `074` (Merchandise return, EBT cash benefits) ❌; **Account Number** = `427022598458621374148373` (24 digits); **Card Discretionary Block Data** = `276238144131488164839712809595…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `001861`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** Merchandise Return with Card Type `074` (cash benefits) - not a supported EBT transaction.<br><br>**Corrected version.** Remove (keep the `073` food-stamp version), or turn it into one "not supported → declined" negative.

</td>
</tr>

<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**90 TCs in 8 BRs**<br>• **BR4** ECA/TeleCheck Service Check: 8 TCs (TC-004398, TC-004400, …)<br>• **BR5** InComm Stored Value: 4 TCs (TC-003740, TC-003762, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 4 TCs (TC-004587, TC-004610, …)<br>• **BR7** First Data Loyalty Solutions Loyalty: 8 TCs (TC-003566, TC-003568, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 16 TCs (TC-000367 to TC-000368, TC-000371 to TC-000372, …)<br>• **BR9** Maestro Direct Debit: 18 TCs (TC-002530 to TC-002532, TC-002599 to TC-002601, …)<br>• **BR10** Transactive EBT (Texas) EBT: 16 TCs (TC-004102 to TC-004103, TC-004106 to TC-004107, …)<br>• **BR11** Deluxe EBT: 16 TCs (TC-000043 to TC-000044, TC-000047 to TC-000048, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(AVS / CVV option tests for a non-credit card)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Address-verification (AVS) and card-verification (CVV) option tests are still generated for EBT, stored value, loyalty, check and PIN-debit cards.**<br><br>**§10.1.3** (p.86): *"Address Verification Service (AVS) is a credit card authorization tool used for transactions performed primarily in a non-face-to-face environment"*; **Table 004** (p.554) defines card-verification lengths only for American Express (4), Discover (3), Visa (3) and MasterCard (3).<br><br>**Stored value (BR5, BR6):** §10.7.5 Postal Code Capture (p.130-131) lets the device send the ZIP Code in Table 003, but *"The value of the ZIP Code™ is not validated by the issuer and does not have any bearing on the approval or decline of a transaction. The ZIP Code™ is used for reporting purposes only."* - so sending Table 003 is valid, while expecting *"AVS or NVS or Both Information returned"* is not. **Loyalty (BR7):** the Loyalty Card Transaction Request has no Segment 111 (§11.2.1, p.174-175), so the tables cannot even be sent.<br><br>TCs named "… sending avs = true (AVS or NVS or Both Information returned)" and "… with CVV Information (match / no match), result returned → approved".<br><br>**Appears in 8 BRs:** BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11.<br>• **BR4** ECA/TeleCheck Service Check – 8 TCs (previous run: 8)<br>• **BR5** InComm Stored Value – 4 TCs (previous run: 8)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 4 TCs (previous run: 8)<br>• **BR7** First Data Loyalty Solutions Loyalty – 8 TCs (previous run: 8)<br>• **BR8** A Toda Hora Banco Popular EBT – 16 TCs (previous run: 8)<br>• **BR9** Maestro Direct Debit – 18 TCs (previous run: 12)<br>• **BR10** Transactive EBT (Texas) EBT – 16 TCs (previous run: 8)<br>• **BR11** Deluxe EBT – 16 TCs (previous run: 8)<br><br>**Previous run (08-12):** same defect (S.No 13 of the previous report, 68 TCs) - not fixed; it grew with the card-type variants.<br><br>**Fix:** generate AVS / CVV scenarios only for the credit (and fleet, where PIPS allows) BRs.

</td>
<td align="left" valign="top">

**Test case:** **TC-000043** (BR1_TS1_TC39)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved [Card Type 073]*<br><br>**File:** `TD-TC-000043.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000043.json, purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps); **Account Number** = `965863133201713784960248` (24 digits); **Card Discretionary Block Data** = `176684998590161624863767038119…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000431`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `061`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>• Table `003` = `00306327249938829837210341176`<br><br>**What is wrong.** AVS / CVV option test on an EBT card.<br><br>**Corrected version.** Remove.

</td>
</tr>

<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**83 TCs in 9 BRs**<br>• **BR1** MasterCard Credit: 10 TCs (TC-001077, TC-001100, …)<br>• **BR2** MasterCard Fleet: 7 TCs (TC-000665, TC-000689, …)<br>• **BR3** Valero Proprietary: 16 TCs (TC-001687 to TC-001688, TC-001727 to TC-001728, …)<br>• **BR5** InComm Stored Value: 4 TCs (TC-003675, TC-003688, …)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 4 TCs (TC-004522, TC-004535, …)<br>• **BR8** A Toda Hora Banco Popular EBT: 8 TCs (TC-000355 to TC-000356, TC-000407 to TC-000408, …)<br>• **BR9** Maestro Direct Debit: 18 TCs (TC-002509 to TC-002511, TC-002578 to TC-002580, …)<br>• **BR10** Transactive EBT (Texas) EBT: 8 TCs (TC-004090 to TC-004091, TC-004142 to TC-004143, …)<br>• **BR11** Deluxe EBT: 8 TCs (TC-000031 to TC-000032, TC-000083 to TC-000084, …)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Duplicate Time-out Reversal TCs)<br><br>🟡 **Present in previous run too, not reported before**

</td>
<td align="left" valign="top">

**Each "… (no response), then Time-out Reversal → approved" test exists twice - tagged `[technique Valid flow]` and `[technique Fault / recovery]` - and the two copies execute the same test.**<br><br>Both copies inject the same fault on step 1 (*"no usable response (fault injected)"*), send the same Time-out Reversal and accept the same result; the messages differ only in the random stand-in values (card number, discretionary data, sequence number, EMV placeholder). The "Fault / recovery" copy also lists an unrelated rule as its basis: *"The Partial Approval Indicator is required in a FSA/HRA Purchase Reversal transaction"* (BR-89-10, p.89).<br><br>**Appears in 9 BRs:** BR1, BR2, BR3, BR5, BR6, BR8, BR9, BR10, BR11.<br>• **BR1** MasterCard Credit – 10 duplicate TCs (previous run: 10)<br>• **BR2** MasterCard Fleet – 7 duplicate TCs (previous run: 7)<br>• **BR3** Valero Proprietary – 16 duplicate TCs (previous run: 8)<br>• **BR5** InComm Stored Value – 4 duplicate TCs (previous run: 4)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 4 duplicate TCs (previous run: 4)<br>• **BR8** A Toda Hora Banco Popular EBT – 8 duplicate TCs (previous run: 4)<br>• **BR9** Maestro Direct Debit – 18 duplicate TCs (previous run: 6)<br>• **BR10** Transactive EBT (Texas) EBT – 8 duplicate TCs (previous run: 4)<br>• **BR11** Deluxe EBT – 8 duplicate TCs (previous run: 4)<br><br>**Effect:** executed twice, reported twice; inflated TC counts.<br><br>**Previous run (08-12):** same duplication (51 duplicate TCs) - not reported before; it grew with the card-type variants.<br><br>**Fix:** keep one Time-out Reversal TC per entry mode (or make the two techniques genuinely different, e.g. no response vs. late response).

</td>
<td align="left" valign="top">

**Test case:** **TC-001077** (BR1_TS1_TC17)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery]*<br><br>**Files:** `TD-TC-001077.step1.purchase.json`, `TD-TC-001077.step2.timeout-reversal.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001077.step1.purchase.json, purchase):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `083`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit); **Account Number** = `5168020873471820` (16 digits); **Card Discretionary Block Data** = `270420158311095` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `010771`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `042`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `6955058836737806546945792472…` (999 characters); EMV Additional Information = `U8JUQMZFY9KVCTY9DZH9…` (984 chars).<br><br>**Step 2 (TD-TC-001077.step2.timeout-reversal.json, timeout_reversal):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `083`.** **Prompt Code** = `Z` + `020` (Time-out Reversal, Credit); **Account Number** = `5168020873471820` (16 digits); **Card Discretionary Block Data** = `270420158311095` (15 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `010771`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` = `12`<br><br>**What is wrong.** Executes the same test as TC-001072 (EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow]): same messages apart from random stand-in values, same injected fault, same expected result.<br><br>**Corrected version.** Remove TC-001077 (keep TC-001072).

</td>
</tr>

<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**72 TCs** in **BR7** First Data Loyalty Solutions Loyalty<br>TC-003544 to TC-003548<br>TC-003553 to TC-003563<br>TC-003565 to TC-003566<br>TC-003568<br>TC-003576 to TC-003580<br>TC-003582 to TC-003592<br>TC-003594 to TC-003595<br>TC-003597<br>TC-003620 to TC-003624<br>TC-003626 to TC-003636<br>TC-003638 to TC-003639<br>TC-003641 to TC-003643<br>TC-003645 to TC-003646<br>TC-003651 to TC-003652<br>TC-003654 to TC-003655<br>TC-003657 to TC-003659<br>TC-003661 to TC-003663<br>TC-003665<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Entry-mode variants are duplicates)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR7 – First Data Loyalty Solutions Loyalty.<br><br>**The loyalty "Magnetic Stripe", "Contactless Magnetic Stripe" and "Contactless Mobile Commerce Device" variants send the same message.**<br><br>The **Loyalty Card Transaction Request** (§11.2.1, p.174-175) carries only Segments 100, 108 and 114 - there is no Segment 111, so Table 005 (POS Entry Mode) cannot be sent; the variants differ only in their names and random values. (The keyed variant is now different - it sends the keyed expiry.)<br><br>**72 TCs** (previous run: 84).<br><br>**Previous run (08-12):** same defect (S.No 12) - still open.<br><br>**Fix:** keep one swiped variant (plus keyed, which sends the keyed expiry).

</td>
<td align="left" valign="top">

**Test case:** **TC-003576** (BR1_TS2_TC1)<br><br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved*<br><br>**File:** `TD-TC-003576.json` · status `blocked_verification` · producer verification `REJECTED_FINAL`<br><br>**Step 1 (TD-TC-003576.json, purchase):** **Message.** `Loyalty Card Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 108).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty); **Account Number** = `185040475932541843281005` (24 digits); **Card Discretionary Block Data** = `051238824999791355125511882521…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `035761`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 108 (Loyalty), Length `120`.** Program ID `404881`; Points to Redeem `114060`; Coupon ID `5947186004189780842`; Update Code ``; Payment Tender Type `VS`.<br><br>**What is wrong.** Same request as the Magnetic Stripe variant.<br><br>**Corrected version.** Remove the duplicate variant.

</td>
</tr>

<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**64 TCs in 9 BRs**<br>• **BR2** MasterCard Fleet: 5 TCs (TC-000735 to TC-000739)<br>• **BR4** ECA/TeleCheck Service Check: 8 TCs (TC-004401 to TC-004408)<br>• **BR5** InComm Stored Value: 2 TCs (TC-003741 to TC-003742)<br>• **BR6** ESI Loyalty (Canada) Stored Value: 3 TCs (TC-004588 to TC-004590)<br>• **BR7** First Data Loyalty Solutions Loyalty: 7 TCs (TC-003569 to TC-003575)<br>• **BR8** A Toda Hora Banco Popular EBT: 10 TCs (TC-000373 to TC-000382)<br>• **BR9** Maestro Direct Debit: 9 TCs (TC-002533 to TC-002541)<br>• **BR10** Transactive EBT (Texas) EBT: 10 TCs (TC-004108 to TC-004117)<br>• **BR11** Deluxe EBT: 10 TCs (TC-000049 to TC-000058)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Unsupported transaction generated as a positive)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Transactions that the program's support list does not include are still generated as positive tests with no expected result** ("… (support to confirm) → outcome awaits SME").<br><br>**Appears in 9 BRs:** BR2, BR4, BR5, BR6, BR7, BR8, BR9, BR10, BR11.<br>• **BR2** MasterCard Fleet – 5 TCs - PIPS 2025-1 §7.1.1 (p.51) does not list `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation (previous run: 5)<br>• **BR4** ECA/TeleCheck Service Check – 8 TCs - §10.8.2 (p.132) does not list `6` Mail/Phone Purchase, `7` Merchandise return, `8` Purchase reversal, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation, `Z` Time-out Reversal (previous run: 8)<br>• **BR5** InComm Stored Value – 2 TCs - §10.7.3 (p.128) does not list `6` Mail/Phone Purchase, `B` Mail/Phone Authorization Only (previous run: 2)<br>• **BR6** ESI Loyalty (Canada) Stored Value – 3 TCs - §10.7.3 (p.128) does not list `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only (previous run: 3)<br>• **BR7** First Data Loyalty Solutions Loyalty – 7 TCs - §10.9.2/§10.9.3 (p.135-136) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `7` Merchandise return, `A` Account Verification, `B` Mail/Phone Authorization Only, `E` Balance Inquiry, `S` Cancellation (previous run: 7)<br>• **BR8** A Toda Hora Banco Popular EBT – 10 TCs - §10.5.3 (p.114) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation (previous run: 5)<br>• **BR9** Maestro Direct Debit – 9 TCs - §10.2.2 (p.97) does not list `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only (previous run: 3)<br>• **BR10** Transactive EBT (Texas) EBT – 10 TCs - §10.5.3 (p.114) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation (previous run: 5)<br>• **BR11** Deluxe EBT – 10 TCs - §10.5.3 (p.114) does not list `3` POS Authorization Only, `6` Mail/Phone Purchase, `A` Account Verification, `B` Mail/Phone Authorization Only, `S` Cancellation (previous run: 5)<br><br>**Previous run (08-12):** same defect (S.No 16) - still open; doubled/tripled in EBT and Maestro with the card-type variants.<br><br>**Fix:** make them negative "not supported for this card → declined" tests on a valid original (as this run already does for the stored-value Void of a Merchandise Return), or drop them.

</td>
<td align="left" valign="top">

**Test case:** **TC-000049** (BR1_TS1_TC43)<br><br>**Name:** *BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME [Card Type 073]*<br><br>**File:** `TD-TC-000049.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-000049.json, moto_purchase):** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `02` (Segments 100, 111).<br>**Segment 100, Length `127`.** **Prompt Code** = `6` + `073` (Mail/Phone Purchase, EBT food stamps); **Account Number** = `009633708662485827254070` (24 digits); **Card Discretionary Block Data** = `281778583371512903415779229483…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000491`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br><br>**What is wrong.** A transaction outside the EBT support list is a positive test without an oracle.<br><br>**Corrected version.** Negative test: expect a decline (or remove).

</td>
</tr>

<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**48 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-004409<br>TC-004412 to TC-004417<br>TC-004419 to TC-004420<br>TC-004422<br>TC-004437<br>TC-004440 to TC-004445<br>TC-004447 to TC-004448<br>TC-004450<br>TC-004461 to TC-004469<br>TC-004481 to TC-004489<br>TC-004492<br>TC-004494<br>TC-004496<br>TC-004498<br>TC-004500<br>TC-004502<br>TC-004504<br>TC-004506<br>…<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Contactless / mobile entry modes for a paper check)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**Paper checks are "tapped": contactless MSR (`91`) and contactless mobile (`82`) entry modes are still generated for check transactions.**<br><br>**§10.8.1** (p.132) defines only *"Swiped entry requirements"* (MICR data) and *"Manual entry requirements"* (driver's licence) for check processors.<br><br>**48 TCs** (names "Contactless Magnetic Stripe …" / "Contactless Mobile Commerce Device …"; previous run: 60).<br><br>**Previous run (08-12):** same defect (S.No 14) - still open.<br><br>**Fix:** limit check entry modes to MICR read (`90x`) and keyed (`01x`).

</td>
<td align="left" valign="top">

**Test case:** **TC-004437** (BR1_TS4_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved*<br><br>**File:** `TD-TC-004437.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004437.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `046` (POS Purchase/Capture, ECA/TeleCheck Service); **Account Number** = `476922901980800842059357` (24 digits); **Card Discretionary Block Data** = `157064369758899013547063108069…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `044371`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `821` → 82 = Contactless mobile commerce device<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T760615843A793426012363120985C207459`; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Contactless mobile entry for a check.<br><br>**Corrected version.** Remove.

</td>
</tr>

<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**44 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-004451 to TC-004459<br>TC-004461 to TC-004469<br>TC-004471 to TC-004479<br>TC-004481 to TC-004489<br>TC-004495 to TC-004498<br>TC-004507 to TC-004510<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Authorization Only generated for checks)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**An Authorization Only family is still generated for check processing.**<br><br>**§10.8.2 Supported Transaction Types** (p.132): *"The following transaction is supported for check processing: • Purchase"*.<br><br>**44 TCs** use Transaction Type `3` (POS Authorization Only): "Authorization Only → approved", "Authorization Only, then Purchase/Capture …", totals flows and negatives built on them (previous run: 48).<br><br>**Previous run (08-12):** same defect (S.No 15) - still open.<br><br>**Fix:** remove the family (keep one "not supported → declined" negative).

</td>
<td align="left" valign="top">

**Test case:** **TC-004451** (BR1_TS5_TC1)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br><br>**File:** `TD-TC-004451.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004451.json, auth_only):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `3` + `046` (POS Authorization Only, ECA/TeleCheck Service); **Account Number** = `606276807775912444933034` (24 digits); **Card Discretionary Block Data** = `386512271163787121960546814260…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `044511`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T209381178A529211473587461080C892246`; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Authorization Only is not a check transaction.<br><br>**Corrected version.** Purchase/Capture only.

</td>
</tr>

<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**13 TCs in 7 BRs**<br>• **BR2** MasterCard Fleet: 1 TC (TC-000737)<br>• **BR3** Valero Proprietary: 2 TCs (TC-001789 to TC-001790)<br>• **BR4** ECA/TeleCheck Service Check: 3 TCs (TC-004404 to TC-004406)<br>• **BR7** First Data Loyalty Solutions Loyalty: 1 TC (TC-003573)<br>• **BR8** A Toda Hora Banco Popular EBT: 2 TCs (TC-000379 to TC-000380)<br>• **BR10** Transactive EBT (Texas) EBT: 2 TCs (TC-004114 to TC-004115)<br>• **BR11** Deluxe EBT: 2 TCs (TC-000055 to TC-000056)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on transaction sent without its original)<br><br>🟢 **Improved, still open**

</td>
<td align="left" valign="top">

**Single-leg follow-ons (Cancellation, Purchase Reversal, Time-out Reversal) are sent with no original transaction to refer to.**<br><br>A follow-on is matched to its original (Element 5, p.368; Element 86 Sequence Number *"must persist"*, p.409). Without an original the host declines for *"no original"*, so a "support to confirm" expectation cannot be proven. The producer's own release check flags them `FOLLOW_ON_ALONE` and still ships them.<br><br>**Appears in 7 BRs:** BR2, BR3, BR4, BR7, BR8, BR10, BR11.<br>• **BR2** MasterCard Fleet – TC-000737 (previous run: 1)<br>• **BR3** Valero Proprietary – TC-001789, TC-001790 (previous run: 1)<br>• **BR4** ECA/TeleCheck Service Check – TC-004404, TC-004405, TC-004406 (previous run: 5)<br>• **BR7** First Data Loyalty Solutions Loyalty – TC-003573 (previous run: 1)<br>• **BR8** A Toda Hora Banco Popular EBT – TC-000379, TC-000380 (previous run: 2)<br>• **BR10** Transactive EBT (Texas) EBT – TC-004114, TC-004115 (previous run: 2)<br>• **BR11** Deluxe EBT – TC-000055, TC-000056 (previous run: 2)<br><br>**Previous run (08-12):** 19 TCs (S.No 17) - fixed in ESI, InComm and Maestro; still open elsewhere.<br><br>**Fix:** add the original leg, or drop the TC.

</td>
<td align="left" valign="top">

**Test case:** **TC-004404** (BR1_TS1_TC17)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME*<br><br>**File:** `TD-TC-004404.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004404.json, reversal):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `8` + `046` (Purchase reversal, ECA/TeleCheck Service); **Account Number** = `227958890002287033388069` (24 digits); **Card Discretionary Block Data** = `052938205492286882543803128677…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `044041`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `112`.** **MICR Data** = `0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8`; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Purchase Reversal with no original purchase in the TC.<br><br>**Corrected version.** Add the original leg first.

</td>
</tr>

<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**10 TCs** in **BR1-OPS** Terminal & Host Operations (new sub-package inside BR1)<br>TC-004038 to TC-004047<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Proprietary Data Load has no Day-Close setup)<br><br>🆕 **New in this run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR1-OPS – Terminal & Host Operations (new sub-package inside BR1).<br><br>**The Proprietary Data Load TCs are single requests with no Day-Close precondition linked to them.**<br><br>**What the spec says.** §11.7.6 (p.199): *"Data Element 83 (Response Code) which is returned on an End of Day Totals Response, indicates that the Proprietary Data is available for loading. When indicated that this data is available, the POS device will format a Proprietary Data Load Request."* - *"The Proprietary Data Load functions occur at end of day only as part of the Day Close processing. These functions are prompted as part of End of Day Totals Response and cannot be supported at any time of the day."*<br><br>**What this run delivers.** 10 TCs (5 positives, 5 negatives), each one Proprietary Data Load Request: no End-of-Day Totals step, an empty `procedure`, and no stated setup - only TC-004041 / TC-004046 ask for *"A host set up with pending host discount data"*, even though TC-004041 is named "… after a Totals Response with proprietary data pending". The fields that §12.16 (p.255) says *"come from the Host"* (Card Table Load Version, Load Control Key) are generated defaults (`platform_default`) with no link to a host response.<br><br>**Effect:** nothing in the TC makes the request run inside Day Close after a Totals Response that announced the data, so the positives cannot be expected to succeed as delivered.<br><br>**Previous run (08-12):** the operations package did not exist.<br><br>**Fix:** either chain End-of-Day Totals → Proprietary Data Load in the TC, or state an explicit Day-Close setup (a Totals Response whose Response Code says proprietary data is available) and link the host-supplied fields to it.

</td>
<td align="left" valign="top">

**Test case:** **TC-004041** (BROP_TS5_TC4)<br><br>**Name:** *BUYPASS ATL105 Terminal & Host Operations MERCHANT 01 POS Proprietary Data Load Request: Retrieve host discount data after a Totals Response with proprietary data pending*<br><br>**File:** `TD-TC-004041.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004041.json, data_host_discount):** **Message.** `Proprietary Data Load Request`, version `ATL105`, **Number of Segments** = `1` (Segments 118).<br>**Segment 118 (Proprietary Data Load), Length `0193`.** **Prompt Code** = `904` (Host Discount data); Prompt Code Pending `0901`; Device Card Table Version `5749145189888308…`; **Card Table Load Version** = `6600662264300072…` ❌; Card Table Type `0001`; **Load Control Key** = `NC8W2N5A2DWLVVBH…` ❌; Host Discount Timestamp `202506151430`.<br><br>**What is wrong.** A single Proprietary Data Load Request with no Day-Close setup; the host-supplied fields are generated defaults.<br><br>**Corrected version.** Step 1 End-of-Day Totals (or a stated Day-Close setup) → step 2 this request, with Card Table Load Version / Load Control Key taken from the host response.

</td>
</tr>

<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**4 TCs** in **BR4** ECA/TeleCheck Service Check<br>TC-004395<br>TC-004417<br>TC-004431<br>TC-004445<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Network Token response expected for a check)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR4 – ECA/TeleCheck Service Check.<br><br>**"Purchase/Capture (Network Token Data Response returned) → approved" is still generated for checks.** Network Token Data (Segments 153/154) carries card-network token data; a check has no network token.<br><br>**4 TCs** (previous run: 4).<br><br>**Previous run (08-12):** same defect (S.No 18) - still open.<br><br>**Fix:** remove.

</td>
<td align="left" valign="top">

**Test case:** **TC-004395** (BR1_TS1_TC10)<br><br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Network Token Data Response returned) → approved*<br><br>**File:** `TD-TC-004395.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-004395.json, purchase):** **Message.** `ECA/TeleCheck Service Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 110, 111, 113).<br>**Segment 100, Length `127`.** **Prompt Code** = `0` + `046` (POS Purchase/Capture, ECA/TeleCheck Service); **Account Number** = `457020589445286100201085` (24 digits); **Card Discretionary Block Data** = `183427844767801314041148304919…` (51 chars); **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `043951`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `026`:**<br>• Table `005` = `901` → 90 = Magnetic stripe read, full track data<br>• Table `031` = `12`<br>**Segment 110 (Check Data), Length `098`.** **MICR Data** = `T521582363A825122921332045947C424824`; Driver's License = ``; State Code = ``; Check Number = ``; Check Type = `P`; **Alternate MICR IND** = `Y`.<br>**Segment 113 (ECA/TeleCheck), Length `051`.**<br><br>**What is wrong.** Response check that cannot occur for this program.<br><br>**Corrected version.** Remove.

</td>
</tr>

<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**2 TCs** in **BR1** MasterCard Credit<br>TC-001658 to TC-001659<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(Negative test breaks more than one rule)<br><br>🟠 **Still open from previous run**

</td>
<td align="left" valign="top">

**Appears in 1 BR:** BR1 – MasterCard Credit.<br><br>**Negative TCs that should break exactly one rule break several.**<br><br>The "Variable Information Indicator value not in its documented valid values" TC also sends Table `AAA` with a wrong length; the "Variable Information one byte over its documented maximum length" TC puts the 983 characters into **Table 005** (POS Entry Mode destroyed) and sends Segment 111 Length with 4 digits (Element 84 allows 3 for Segment 111, p.406-407).<br><br>**2 TCs** (previous run: 2). (Negatives that break a second rule only because of the follow-on entry-mode regression are counted in S.No 7.)<br><br>**Previous run (08-12):** same defect (S.No 19) - still open.<br><br>**Fix:** mutate only the target field on a valid message; recompute lengths.

</td>
<td align="left" valign="top">

**Test case:** **TC-001659** (BR1_TS30_TC1)<br><br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Variable Information one byte over its documented maximum length → declined*<br><br>**File:** `TD-TC-001659.json` · status `pending_sme` · producer verification `PASS`<br><br>**Step 1 (TD-TC-001659.json):** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130).<br>**Segment 100, Length `079`.** **Prompt Code** = `E` + `020` (Balance Inquiry, Credit); **Account Number** = `5120059711968081` (16 digits); **Card Discretionary Block Data** = `310420195359216` (15 chars); **Encrypted PIN Block** = (not sent); **Sequence Number** = `016591`; **Terminal Identifier** = `JX41894821001`.<br>**Segment 111, Length `1019`:**<br>• Table `005` = `AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA…` ❌<br>• Table `031` = `12`<br>• Table `030` = `0100000004`<br>**Segment 130 (EMV), Length `2034`.** EMV Chip Data Length `999`; **EMV Chip Data** = `0847705314483410856196945944…` (999 characters); EMV Additional Information = `DIFADBN01UGC4Z72EYUI…` (984 chars).<br><br>**What is wrong.** The mutation also breaks Table 005, its length and the Segment 111 length.<br><br>**Corrected version.** Keep Table 005 = `071`; add a separate table carrying 983 characters; recompute lengths.

</td>
</tr>

</tbody>
</table>
