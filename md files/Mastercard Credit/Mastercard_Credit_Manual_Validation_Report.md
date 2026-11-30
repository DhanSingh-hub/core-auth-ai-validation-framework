# ATL105 Mastercard Credit – Test Data Validation Report

| Item | Value |
|---|---|
| Product / program | BUYPASS ATL105 – **Mastercard Credit** (Card Type `020` Credit – Appendix E p.521) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications **2026-4** (October 09, 2026) – `regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf` (text: `extracted_text_new.txt`) |
| Delivery reviewed | `C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Desktop\mastercard_credit_new - Copy (2)\` – generated package "plan v10" |
| Test case catalog | `test_cases\test_cases.jsonl` – BR1 Mastercard Credit (network): **1,861 TCs** (1,724 host + 137 device) |
| Test data | `test_data\` – **2,147 files** for 1,710 TCs |
| Review type | **QA validation, same method as the Interlink Debit review.** 40 sampled TCs (5 per entry mode) were read field by field and compared with the ATL105 layouts, element definitions and appendices. Every check was then run as a script over all 2,147 test data files to count the impact of each defect. Page numbers are 2026-4 PDF page numbers |
| Scope | 8 entry modes × 5 sampled TCs = **40 test cases, 64 test data files**, plus a delivery-wide scan of the BR1 test data. The two shared BRs (`data_element_validation\`, `terminal_and_host_operations\`) are **not** in scope (section 12) |
| Validation date | 2026-11-16 |
| Overall result | **40 / 40 sampled TCs FAIL.** 9 test-data defects (D-01 – D-09) and 5 catalog / process gaps (G-01 – G-05) |

---

## Contents

1. Overview
2. Executive summary
3. Validation approach
4. Test case review summary (40 TCs)
5. Baseline field verdicts (all entry modes)
6. Detailed findings by entry mode
7. Delivery-wide findings outside the sample
8. Consolidated defect log
9. Defect × entry-mode matrix
10. What conforms to the specification
11. Open questions
12. Not covered by this report
13. Recommendations

---

## 1. Overview

| Entry mode | PAN Entry Mode (App. J p.638) | Catalog TCs | Catalog status | Sampled | Result |
|---|---|---|---|---|---|
| EMV Contact Chip | `05` | 359 | ready 84 · needs_client_input 231 · requires_review 40 · blocked 4 | 5 | 5 FAIL |
| EMV Contactless Chip | `07` | 209 | ready 88 · needs_client_input 80 · requires_review 39 · blocked 2 | 5 | 5 FAIL |
| Magnetic Stripe | `90`, follow-ons `02` | 314 | ready 80 · needs_client_input 73 · requires_review 159 · blocked 2 | 5 | 5 FAIL |
| Contactless Magnetic Stripe | `91` | 186 | ready 77 · needs_client_input 74 · requires_review 33 · blocked 2 | 5 | 5 FAIL |
| Manual / Keyed | `01` | 236 | ready 121 · needs_client_input 68 · requires_review 46 · blocked 1 | 5 | 5 FAIL |
| Chip Fallback | `79` only | 174 | ready 77 · needs_client_input 66 · requires_review 30 · blocked 1 | 5 | 5 FAIL |
| Credential on File | `10` | 198 | ready 80 · needs_client_input 54 · requires_review 17 · pending_sme 47 | 5 | 5 FAIL |
| Contactless Mobile Commerce Device | `82` | 185 | pending_sme 183 · blocked 2 | 5 | 5 FAIL |
| **Total** | | **1,861** | | **40** | **40 FAIL** |

Delivery inventory:
- 1,861 catalog TCs: 1,466 positive, 392 negative, 3 boundary. Transaction families: Purchase, Authorization Only, Merchandise Return, Mail/Phone Purchase and Authorization Only, Balance Inquiry. Contexts: general, Petroleum attended / unattended, Hospitality, MCC 5542 / 5552 / 6051 / 6211.
- 1,710 TCs have test data: 2,147 files, of which 1,372 are single-message files and 775 are `stepN` files of multi-leg flows.
- 151 TCs have no test data: 137 device-level TCs, which is legitimate, and 14 `blocked_no_test_data`.
- **Every test data file belongs to a catalog TC.** No orphans, unlike Interlink G-03.
- Manual (`01`) and Credential on File (`10`) are **permitted for Mastercard credit** (p.81 §10.1.1.3; App. J note 2). The two Interlink scenario defects, D-09 and D-10, do not apply here.

---

## 2. Executive Summary

1. **The test data is structurally much better than the Interlink delivery.** In all 40 sampled TCs:
   - Account Number and Track 2 data are populated, and the PANs are Luhn-valid Mastercard numbers.
   - All segment lengths recompute exactly.
   - Prompt Codes are right for every leg: `S` for Auth Only cancellation (p.85) and CAT codes `4` / `5` on unattended terminals.
   - Follow-on legs carry the original Sequence Number, amount, PAN and Terminal ID, with truncated Track 2 (`YYMM`) and `90 → 02`.
   - EMV E188 / E118 / E189, Table 030 and Table 031 are correct.
2. **Every file carries a Terminal Identifier whose State Code is not a US state** (**D-01**). The codes are `72` Yukon, `57` Armed Forces Americas, `67` Northwest Territories and `68` Ontario. This conflicts with the US terminal country `0840` in the EMV data. It affects 1,530 TCs and 1,843 files, and it is the reason the 25 otherwise-clean sampled TCs fail.
3. **The EMV chip data is a static template** (**D-02**). The same Application Cryptogram `B4302C8AE8B7E91C` appears in 548 of 550 EMV files, with the same ATC, transaction date, TVR, IAD and AIP, across different cards and amounts. The unpredictable number repeats up to 96 times. ATL105 requires the *exact values from the card-to-terminal interface* (p.478). Contactless files also reuse the **contact** template (**D-03**).
4. **Several positive TCs that expect "approved" contain values that cannot be approved:**
   - E33 holds the literal text `PIN` (**D-05**, 20 TCs).
   - "Online PIN" TCs send no PIN block (**D-04**, 4 TCs).
   - The "optional Segment 100" TCs fill every optional field with junk (**D-06**, 8 TCs): Cash Amount on Mastercard credit, an Approval Number that turns the Auth Only into a preauthorized request, PIN `16`, Fuel `1` and Local Date.
5. **440 TCs cannot be executed yet.** Their Seg 111 tables still hold `<AWAITING:…>` client inputs (**D-07**).
6. **Contactless Mobile (`82`)** sends only Track 2 data, with no token, NFC, Segment 123 or Table 030 data. All 185 of these TCs are `pending_sme` (**D-08**).
7. **Coverage and catalog gaps:**
   - Chip Fallback is modelled only as `79` (fallback to manual). The swiped fallback `80` defined on p.162 is never tested (**G-01**).
   - 158 positive multi-leg TCs give their reversal, TOR or cancellation legs no expected response (**G-03**).
   - The generator marks all 1,724 host TCs `verification: PASS` (**G-05**).

---

## 3. Validation Approach

### 3.1 Sampling

Five **positive** TCs per entry mode, using the **same scenarios** in every mode so the modes can be compared. Negative TCs were not sampled, because they break fields on purpose. For example, *"Purchase Reversal with Sequence Number different → declined"*.

| Scenario | Purpose | Spec basis |
|---|---|---|
| T1 – Purchase/Capture approved | Baseline single-leg credit purchase | p.83; App. G p.545 code `0` |
| T2 – Authorization Only approved | Most common TC family (1,091 single-leg Auth Only TCs) | App. G code `3`; response `2` p.403 |
| T3 – Purchase → Purchase Reversal | Follow-on rules: Approval No., Sequence No., truncated Track 2, amount | p.81, p.84, E5 p.368, E86 p.409, App. J note 1 |
| T4 – Purchase → Time-out Reversal | TOR: same Sequence Number, requested amount | p.84, E86 p.409 |
| T5 – Authorization Only → Cancellation | Authorization Only Reversal (`S`) | p.85 §10.1.2.2 |

### 3.2 What was checked

| Area | Checks | Spec reference |
|---|---|---|
| Data Section 1 | E55 `ATL105`; E63 = number of segments present | E63 p.395 |
| Segment 100 (17 fields) | Order, presence, format and length; Segment Length recomputed (fields + 17 separators) | 12.1 p.223–225; E2 p.363, E5 p.368, E12 p.371–372, E17 p.375, E33 p.382, E44 p.386, E49 p.388, E58 p.393, E78 p.400, E86 p.409, E102 p.417, E121 p.440; App. D p.514–517; App. E p.521; App. G p.545–546 |
| Segment 111 | Table 005 (App. J p.638), Table 030 (p.568, App. Q p.690–696), Table 031 (p.569); E112 = data length; Segment Length recomputed (tables + 3 separators, p.246) | 12.10 p.246 |
| Segment 130 | E187–E192, E118; Segment Length recomputed; EMV TLV decode (AID, 5A / 57 absent, 9F02, 9C, 5F34, 5F2A / 9F1A, cryptogram data) | p.476–480; App. R p.697; App. T p.701 |
| Credit rules | Track support and truncated Track 2 on follow-ups, manual entry MMYY, partial approval, Auth Only Reversal `S`, no cashback on MC credit, EMV PIN / fallback | 10.1 p.81–85; 10.14 p.160–162 |
| Flow rules | Sequence Number, amount, PAN and Terminal ID linkage; follow-on entry mode (`90 → 02`); Approval Number on reversals | p.84–85, E5 p.368, E86 p.409, App. J note 1 |
| Cross-file | Sequence Number uniqueness per terminal; reuse of EMV random / cryptogram values; terminal-ID state code by context | E86 p.409; E190 p.478 |
| TC integrity | TC leg vs TD message / Prompt Code / entry mode; expected response per leg; status; self-verification | TC catalog |

### 3.3 Verdicts

**PASS** – conforms to ATL105 · **FAIL** – violates ATL105, the EMV rule referenced by ATL105, or the TC's own objective · **BLOCKED** – required value missing because client input is outstanding · **REVIEW** – not decidable from the spec (runtime value, SME or network decision) · **N/A** – conditional field correctly not populated.

---

## 4. Test Case Review Summary

| # | Entry mode | TC ID | Display ID | Scenario | TD files | Status | Result | Defects / gaps |
|---|---|---|---|---|---|---|---|---|
| 1 | EMV Contact | TC-020705 | BR1_TS1_TC7 | T1 Purchase | 1 | ready | FAIL | D-01, D-02 |
| 2 | EMV Contact | TC-018695 | BR1_TS11_TC5 | T2 Auth Only | 1 | ready | FAIL | D-01, D-02 |
| 3 | EMV Contact | TC-023308 | BR1_TS1_TC14 | T3 Purchase → Reversal | 2 | ready | FAIL | D-01, D-02, G-03, G-04 |
| 4 | EMV Contact | TC-023309 | BR1_TS1_TC15 | T4 Purchase → TOR | 2 | ready | FAIL | D-01, D-02, G-03, G-04 |
| 5 | EMV Contact | TC-023509 | BR1_TS11_TC73 | T5 Auth Only → Cancellation | 2 | ready | FAIL | D-01, D-02, G-03 |
| 6 | EMV Contactless | TC-020729 | BR1_TS2_TC5 | T1 Purchase | 1 | ready | FAIL | D-01, D-02, D-03 |
| 7 | EMV Contactless | TC-018809 | BR1_TS12_TC5 | T2 Auth Only | 1 | ready | FAIL | D-01, D-02, D-03 |
| 8 | EMV Contactless | TC-023327 | BR1_TS2_TC12 | T3 Purchase → Reversal | 2 | ready | FAIL | D-01, D-02, D-03, G-03, G-04 |
| 9 | EMV Contactless | TC-023328 | BR1_TS2_TC13 | T4 Purchase → TOR | 2 | ready | FAIL | D-01, D-02, D-03, G-03, G-04 |
| 10 | EMV Contactless | TC-023555 | BR1_TS12_TC73 | T5 Auth Only → Cancellation | 2 | ready | FAIL | D-01, D-02, D-03, G-03 |
| 11 | Magnetic Stripe | TC-020753 | BR1_TS3_TC1 | T1 Purchase | 1 | ready | FAIL | D-01 |
| 12 | Magnetic Stripe | TC-018923 | BR1_TS13_TC2 | T2 Auth Only | 1 | ready | FAIL | D-01 |
| 13 | Magnetic Stripe | TC-023346 | BR1_TS3_TC8 | T3 Purchase → Reversal | 2 | ready | FAIL | D-01, G-03, G-04 |
| 14 | Magnetic Stripe | TC-023347 | BR1_TS3_TC9 | T4 Purchase → TOR | 2 | ready | FAIL | D-01, G-03, G-04 |
| 15 | Magnetic Stripe | TC-023605 | BR1_TS13_TC76 | T5 Auth Only → Cancellation | 2 | ready | FAIL | D-01, G-03 |
| 16 | Contactless MSR | TC-020779 | BR1_TS4_TC1 | T1 Purchase | 1 | ready | FAIL | D-01, D-09 |
| 17 | Contactless MSR | TC-019127 | BR1_TS14_TC1 | T2 Auth Only | 1 | ready | FAIL | D-01, D-09 |
| 18 | Contactless MSR | TC-023367 | BR1_TS4_TC8 | T3 Purchase → Reversal | 2 | ready | FAIL | D-01, D-09, G-03, G-04 |
| 19 | Contactless MSR | TC-023368 | BR1_TS4_TC9 | T4 Purchase → TOR | 2 | ready | FAIL | D-01, D-09, G-03, G-04 |
| 20 | Contactless MSR | TC-023735 | BR1_TS14_TC68 | T5 Auth Only → Cancellation | 2 | ready | FAIL | D-01, D-09, G-03 |
| 21 | Manual / Keyed | TC-020803 | BR1_TS5_TC1 | T1 Purchase | 1 | ready | FAIL | D-01 |
| 22 | Manual / Keyed | TC-019238 | BR1_TS15_TC3 | T2 Auth Only | 1 | ready | FAIL | D-01 |
| 23 | Manual / Keyed | TC-023386 | BR1_TS5_TC8 | T3 Purchase → Reversal | 2 | ready | FAIL | D-01, G-02, G-03, G-04 |
| 24 | Manual / Keyed | TC-023387 | BR1_TS5_TC9 | T4 Purchase → TOR | 2 | ready | FAIL | D-01, G-02, G-03, G-04 |
| 25 | Manual / Keyed | TC-023779 | BR1_TS15_TC71 | T5 Auth Only → Cancellation | 2 | ready | FAIL | D-01, G-02, G-03 |
| 26 | Chip Fallback | TC-020827 | BR1_TS6_TC1 | T1 Purchase (`79`) | 1 | ready | FAIL | D-01, G-01 |
| 27 | Chip Fallback | TC-019351 | BR1_TS16_TC1 | T2 Auth Only (`79`) | 1 | ready | FAIL | D-01, G-01 |
| 28 | Chip Fallback | TC-023405 | BR1_TS6_TC8 | T3 Purchase → Reversal (`79`) | 2 | ready | FAIL | D-01, G-01, G-02, G-03, G-04 |
| 29 | Chip Fallback | TC-023406 | BR1_TS6_TC9 | T4 Purchase → TOR (`79`) | 2 | ready | FAIL | D-01, G-01, G-02, G-03, G-04 |
| 30 | Chip Fallback | TC-023825 | BR1_TS16_TC72 | T5 Auth Only → Cancellation (`79`) | 2 | ready | FAIL | D-01, G-01, G-02, G-03 |
| 31 | Credential on File | TC-020851 | BR1_TS7_TC2 | T1 Purchase | 1 | ready | FAIL | D-01 |
| 32 | Credential on File | TC-019466 | BR1_TS17_TC3 | T2 Auth Only | 1 | ready | FAIL | D-01 |
| 33 | Credential on File | TC-023425 | BR1_TS7_TC10 | T3 Purchase → Reversal | 2 | ready | FAIL | D-01, G-02, G-03, G-04 |
| 34 | Credential on File | TC-023426 | BR1_TS7_TC11 | T4 Purchase → TOR | 2 | ready | FAIL | D-01, G-02, G-03, G-04 |
| 35 | Credential on File | TC-023869 | BR1_TS17_TC79 | T5 Auth Only → Cancellation | 2 | ready | FAIL | D-01, G-02, G-03 |
| 36 | Contactless Mobile | TC-020876 | BR1_TS8_TC1 | T1 Purchase | 1 | pending_sme | FAIL | D-01, D-08 |
| 37 | Contactless Mobile | TC-019585 | BR1_TS18_TC1 | T2 Auth Only | 1 | pending_sme | FAIL | D-01, D-08 |
| 38 | Contactless Mobile | TC-023444 | BR1_TS8_TC8 | T3 Purchase → Reversal | 2 | pending_sme | FAIL | D-01, D-08, G-03, G-04 |
| 39 | Contactless Mobile | TC-023445 | BR1_TS8_TC9 | T4 Purchase → TOR | 2 | pending_sme | FAIL | D-01, D-08, G-03, G-04 |
| 40 | Contactless Mobile | TC-023916 | BR1_TS18_TC67 | T5 Auth Only → Cancellation | 2 | pending_sme | FAIL | D-01, D-08, G-03 |

All 40 TCs carry the TC self-verification status `PASS`. This review does not agree with that status (G-05). **Without D-01, the Magnetic Stripe, Manual and Credential on File TCs (15 of 40) would pass on the test data.** Their remaining items are catalog gaps or open questions only.

---

## 5. Baseline Field Verdicts (all entry modes)

The following verdicts apply to every sampled leg unless section 6 says otherwise. Line numbers refer to the test data JSON.

| Field (line) | Typical value | Spec expectation | Result |
|---|---|---|---|
| E55 Message Format Version | `ATL105` | Fixed `ATL105` | PASS |
| E63 Number of Segments (4) | `03` EMV / `02` non-EMV | = segments present (p.395) | PASS |
| Seg 100 Segment Length (7) | `089` track / `078` keyed or TOR / `084` reversal or cancellation | Sum of fields + 17 separators (p.223); recomputed exactly | PASS (reversal value assumes a 6-byte Approval Number at run time) |
| E44 Information Byte (8) | `0` | `0` single message (p.386) | PASS |
| E102 Terminal Identifier (9) | `JX72948216050257001` | ≤ 22 AN; positions 3–4 = ANSI State Code (p.417, App. D p.514–517) | **FAIL – `72` = Yukon, Canada (D-01)** |
| E78 Prompt Code (10–13) | `0`/`3`/`8`/`Z`/`S` + `020` | App. G p.545–546; App. E `020` Credit p.521; Auth Only reversal = `S` (p.85) | PASS |
| E2 Account Number (14) | `5158644613167836` | Required (p.224); 16-digit Luhn-valid Mastercard range | PASS |
| E12 Card Discretionary Block Data (15) | `311020127370826` (Track 2) / `0730` (keyed) / `3110` (follow-on) | Track 2 after `=` (p.371); keyed MMYY (p.372); follow-ups truncated Track 2 (p.81, App. J note 1) | PASS (keyed follow-ons: G-02) |
| E33 Encrypted PIN Block Data (16) | `""` | Optional for credit / signature (p.162, p.382) | PASS / N/A |
| E79 / E41 / E99 / E17 | `""` | Not applicable to a non-fuel credit purchase; no cashback on MC credit (p.160) | N/A |
| E58 Nonfuel Amount (19) | `1500` | N, ≤ 7 digits (p.393) | PASS |
| E86 Sequence Number (22) | e.g. `207051` | Fixed 6 digits; unique per terminal; same on reversal / TOR / cancellation (p.409) | PASS (no duplicates per terminal across the delivery) |
| E5 Approval Number (23) | `""` on originals and TOR; `<ApprovalNumber from step 1 response>` on reversal / cancellation | Absent on new requests; required and identical on reversals (p.368, p.85) | PASS / REVIEW (runtime value) |
| E49 Local Date/Time (24) | `""` | Preauthorized transactions only (p.225) | N/A |
| E121 Partial Approval Indicator (25) | `1` | Required on all transactions (p.440) | PASS |
| Seg 111 Segment Length | `026` (2 tables) / `042` (3 tables) / `078` (COF, 6 tables) | 6 + Σ(6 + data) + 3 separators (p.246) | PASS |
| Table 005 | per entry mode, position 3 = `1` | App. J p.638–639; follow-on of `90` = `02` | PASS |
| Table 031 | `12` | Hybrid contact + contactless; constant regardless of entry mode (p.569) | PASS |
| Table 030 | `0100000001` (EMV) / `0100100001` (COF) | Required for all EMV and all COF transactions (p.568); App. Q p.690–696 | PASS |

---

## 6. Detailed Findings by Entry Mode

### 6.1 EMV Contact Chip (`05`) – 5 / 5 FAIL

**TC-020705 – T1 Purchase approved · `TD-TC-020705.json`**

| Field (line) | Value | Spec expectation | Result |
|---|---|---|---|
| Message type | EMV Financial Transaction Request | p.270 | PASS |
| Table 005 | `051` | `05` ICC read + `1` PIN capability (App. J p.638–639) | PASS |
| Table 030 | `0100000001` | Required for EMV (p.568); `010` attended on-premise, `0000` customer and card present, `01` POS (App. Q) | PASS |
| Seg 130 Segment Length | `0204` | 3+4+25+3+3+147+3+3+6 + 7 separators (p.270–271) | PASS |
| E187 CA Public Key File Checksum | `2012091700000100000102171` | N, fixed 25 (p.476) | PASS (format) / REVIEW (one value for every terminal) |
| E188 EMV Card Sequence Number | `001` | Fixed 3, right-aligned, zero-padded (p.477) | PASS |
| E189 EMV Chip Data Length | `147` | = bytes of E190 incl. BCD prefix `0145` (p.477) | PASS |
| E190 EMV Chip Data (54) | 22 TLVs | AID present; no 5A / 57 (p.478) | PASS (structure) |
| E191 / E192 / E118 | `001` / `006` / `EMVYES` | App. T p.701 | PASS |

EMV chip data decode:

| Tag | Value | Check | Result |
|---|---|---|---|
| 84 | `A0000000041010` | Mastercard credit AID present (p.478) | PASS |
| 9C | `00` | Goods / services | PASS |
| 9F02 / 9F03 | `000000001500` / `000000000000` | = E58; no cashback | PASS |
| 5F2A / 9F1A | `0840` / `0840` | USD / USA | PASS – **conflicts with E102 `72` Yukon (D-01)** |
| 5F34 | `01` | = E188 | PASS |
| 9F26 Application Cryptogram | `B4302C8AE8B7E91C` | Card-generated ARQC, unique per transaction (p.478 *"exact values that were present on the card to terminal interface"*) | **FAIL – same value in 548 of 550 EMV files (D-02)** |
| 9F36 ATC / 9A date / 95 TVR / 9F10 IAD / 82 AIP | `01D0` / `260101` / `8000048000` / `010103A40000DAC0` / `5800` | Card / transaction specific | **FAIL – identical in every EMV file (D-02)** |
| 9F37 Unpredictable Number | `2CD8811A` | Random per transaction | **FAIL – values reused across files, `D9509DAD` 96 times (D-02)** |
| 9F34 CVM Results | `5E0302` | Signature, successful – valid for credit | PASS |

**TC-018695 – T2 Auth Only · `TD-TC-018695.json`.** Prompt Code `3020`, expected response `2` "Approved – Authorization only" (p.403). All fields as in TC-020705. **FAIL – D-01 (line 9), D-02 (line 54).**

**TC-023308 – T3 Purchase → Purchase Reversal** (`.step1.purchase.json`, `.step2.reversal.json`)

| Check | Step 1 | Step 2 | Spec | Result |
|---|---|---|---|---|
| Message / Prompt Code | EMV FTR / `0020` | FTR / `8020` | Reversal = code `8`; EMV data not required on reversals (p.161) | PASS |
| E12 (15) | `290120151952004` | `2901` | Follow-ups use truncated Track 2 (p.81) | PASS |
| E86 (22) | `233081` | `233081` | Same as original (p.409) | PASS |
| E58 (19) | `1500` | `1500` | Amount = approved amount (p.84) | PASS |
| E5 (23) | `""` | `<ApprovalNumber from step 1 response>` | Required on reversal (p.368) | PASS / REVIEW (runtime) |
| Table 005 | `051` | `051` | Entry mode persists (App. J) | PASS |
| TC leg expectation | `0` ASSERT | **none (tier FLAG)** | Positive flow "→ approved" | **G-03** |
| TC leg message | EMV FTR | "Purchase Reversal" vs TD "Financial Transaction Request" | – | **G-04** |

**TC-023309 – T4 Purchase → TOR.** Step 2: Prompt Code `Z020`, same Sequence Number `233091`, amount `1500`, E5 absent, E12 `2909`, Seg 100 length `078`. PASS on the TOR rules (p.84, p.409). **FAIL – D-01, D-02; G-03, G-04.**

**TC-023509 – T5 Auth Only → Cancellation.** Step 2: Prompt Code `S020` (p.85), same Sequence Number `235091`, Approval Number carried from step 1, amount `1500`. PASS on the Authorization Only Reversal rules. **FAIL – D-01, D-02; G-03.**

### 6.2 EMV Contactless Chip (`07`) – 5 / 5 FAIL

The results match 6.1 field for field. Table 005 is `071` (PASS) and Table 030 is present (PASS). Additional finding:

| Tag | Contactless value | Contact value | Expectation | Result |
|---|---|---|---|---|
| 9F35 Terminal Type / 9F33 Terminal Capabilities | `22` / `E0F0C8` | `22` / `E0F0C8` | Values from the contactless kernel | REVIEW |
| 82 AIP / 9F34 CVM / 9F10 IAD / 9F26 | `5800` / `5E0302` / same / same | identical | Contactless (M/Chip / PayPass) values differ from contact; card-to-terminal values (p.478) | **FAIL – contact template reused for contactless (D-03)** |

Sample files: `TD-TC-020729.json`, `TD-TC-018809.json`, `TD-TC-023327.step1/2`, `TD-TC-023328.step1/2`, `TD-TC-023555.step1/2`. **FAIL – D-01, D-02, D-03** (+ G-03 / G-04 on multi-leg).

### 6.3 Magnetic Stripe (`90`, follow-ons `02`) – 5 / 5 FAIL

| Field | Value (TC-020753 / TC-023347) | Spec | Result |
|---|---|---|---|
| Table 005 | `901`; follow-on TOR / cancellation `021` | App. J note 1: follow-ons of `90` use `02` | PASS |
| E12 | `300510138259706` → service code `101` | Track 2 (p.371); magstripe-only card, so a swipe is not a fallback (p.162) | PASS |
| Follow-on E12 | `3206` | Truncated Track 2 (p.81) | PASS |
| Table 030 | absent | Optional for non-EMV, non-COF (p.568) | N/A |

**FAIL – D-01 only** (+ G-03 / G-04 on multi-leg). No other test-data defect.

### 6.4 Contactless Magnetic Stripe (`91`) – 5 / 5 FAIL

| Field | Value (TC-020779) | Spec | Result |
|---|---|---|---|
| Table 005 | `911`; follow-ons `911` | App. J p.638 | PASS |
| E12 (15) | `311020188692558` → service code **`201`** (chip card) | Card is chip-capable; terminal Table 031 = `12` hybrid contactless chip reader (p.569) | **REVIEW – D-09** |

A chip card (`2xx`) on a terminal with contactless-chip capability would normally run the EMV contactless kernel (`07`), not contactless magstripe. Whether `91` with a `2xx` card is a valid MasterCard test needs an SME decision. **FAIL – D-01**, D-09 REVIEW.

### 6.5 Manual / Keyed (`01`) – 5 / 5 FAIL

| Field | Value (TC-020803 / TC-023386) | Spec | Result |
|---|---|---|---|
| Scenario | Manual entry on credit | *"Manual entry is allowed on a credit card transaction"* (p.81) | PASS |
| Table 005 | `011` | App. J | PASS |
| E12 (15) | `0730`, `0131` | Keyed card: expiry **MMYY** (p.372) | PASS |
| Seg 100 length | `078` | Recomputed | PASS |
| Follow-on E12 (TC-023386 step 2) | `3101` (YYMM) – original `0131` (MMYY) | p.372 *"use the same credentials"* vs p.81 truncated Track 2 | **REVIEW – G-02** |

**FAIL – D-01** (+ G-02 / G-03 / G-04).

### 6.6 Chip Fallback (`79`) – 5 / 5 FAIL

| Field | Value (TC-020827 / TC-023405) | Spec | Result |
|---|---|---|---|
| Table 005 | `791` – *"Contact and Contactless chip fallback to manual"* | App. J p.638; manual allowed on credit (p.81) | PASS |
| E12 | `1229`, `1127` (MMYY) | Keyed (p.372) | PASS |
| Follow-on E12 | `2711` (YYMM) | as 6.5 | REVIEW – G-02 |
| Coverage | All 174 Chip Fallback TCs use `79`; **0 TCs use `80`** | p.162: chip card swiped at an EMV device → *"Always send the Fallback Entry Mode of '80'"* | **G-01** |

**FAIL – D-01** (+ G-01 / G-02 / G-03 / G-04).

### 6.7 Credential on File (`10`) – 5 / 5 FAIL

| Field | Value (TC-020851) | Spec | Result |
|---|---|---|---|
| Scenario | MasterCard credit COF | App. J note 2 – `10` applicable to MasterCard Credit | PASS |
| Table 005 | `101` | App. J | PASS |
| Table 030 | `0100100001` – attended, customer present, **card not present** | Required for COF (p.568); App. Q | PASS |
| Table 032 / 049 / 056 | `08001C` / `021C` / `0904C101` | COF indicators | PASS (format) / REVIEW (values) |
| E12 | `0929` (MMYY) | p.372 | PASS |
| Seg 111 length | `078` | 6 + 69 + 3 | PASS |
| Follow-on Table 030 / 032 / 049 / 056 | carried on reversal and TOR | Entry mode persists | PASS |

**FAIL – D-01** (+ G-02 / G-03 / G-04).

### 6.8 Contactless Mobile Commerce Device (`82`) – 5 / 5 FAIL

| Field | Value (TC-020876) | Spec | Result |
|---|---|---|---|
| Table 005 | `821` | App. J p.638 | PASS |
| Content | Seg 100 + Tables 005 / 031 and Track 2 `280620151011379` only | NFC payment (p.142), tokenization Seg 123 (p.267), Table 030 (p.568 – required for Mobile Commerce / In-App) | **FAIL – no NFC / token / wallet / Table 030 data (D-08)** |
| Catalog status | `pending_sme` (all 185 TCs) | – | SME decision outstanding |

**FAIL – D-01, D-08** (+ G-03 / G-04).

---

## 7. Delivery-wide Findings Outside the Sample

The script scan of all 2,147 files found the following positive TCs. They **expect approval but carry values that cannot be approved**.

### 7.1 D-04 – Online PIN CVM with no PIN block

| TC | File | 9F34 | E33 (line 16) | Result |
|---|---|---|---|---|
| TC-020984 | `TD-TC-020984.json` | `420300` (enciphered PIN verified **online**) | `""` | FAIL |
| TC-021070 | `TD-TC-021070.json` | `420300` | `""` | FAIL |
| TC-023318 | `TD-TC-023318.json` | `420300` | `""` | FAIL |
| TC-023337 | `TD-TC-023337.json` | `420300` | `""` | FAIL |

p.162: *"Online PIN: … the PIN is electronically sent to and validated by the card issuer"*. The PIN goes in E33 (p.382). Offline-PIN TCs (`440302`, 13 files) correctly omit E33.

### 7.2 D-05 – E33 Encrypted PIN Block Data = literal `PIN`

TC-020974, TC-021060, TC-021148, TC-021321, TC-021404, TC-021494, TC-021577, TC-021665, TC-021890 and TC-022051 (positive, *"… with Encrypted PIN Block Data = PIN → approved"*), plus 10 negative TCs. In total, **20 files** have `"EncryptedPINBlockData": "PIN"`.
p.382: E33 = a 16–20-byte KSN plus a 16-byte PIN block, *"If composition is invalid … the transaction is declined"*. Approval cannot be expected.

### 7.3 D-06 – "Optional Segment 100" decision-table TCs filled with filler values

TC-020989, TC-021075, TC-021163, TC-021336, TC-021419, TC-021509, TC-021592 and TC-021680 (*"Authorization Only with optional Standard Message Data Segment (segment 100) → approved"*). Example `TD-TC-020989.json`:

| Field | Value | Spec | Result |
|---|---|---|---|
| E33 PIN | `16` | 32–36 character KSN + PIN block (p.382) | FAIL |
| E79 Pump/Lane / E41 Fuel / E99 Tax | `1` / `1` / `1` | Non-fuel merchant; no product data | FAIL |
| E17 Cash Amount | `1` | *"First Data does not support cashback for Visa or MasterCard credit"* (p.160) | FAIL |
| E5 Approval Number | `J38FQA` | Present on a request = **preauthorized, BUYPASS does not go out for authorization** (p.368) | FAIL |
| E49 Local Date/Time | `0615251430` | Preauthorized transactions only (p.225) | FAIL |
| EMV 9C / 9F02 | `00` / `000000001500` | Do not reflect the cash amount, which is itself invalid | FAIL |

The TC tests "optional fields present" by putting meaningless values into all of them, and still expects `approved`.

### 7.4 D-07 – Outstanding client inputs

440 TCs and 440 files still hold `<AWAITING:VariableInformationLength[n]>` / `<AWAITING:VariableInformation[n]>` in Seg 111 (Tables 006, 082, 004, 007, 008, 019 …). Their status is `needs_client_input` (394) or `pending_sme` (46). Seg 111 Segment Length can only be confirmed once these values are supplied. Example: `TD-TC-018696.json`, Table `006`.

---

## 8. Consolidated Defect Log

Severity: **Critical** – blocks execution · **High** – message violates a spec rule, or a positive TC cannot achieve its expected result · **Medium** – data quality / coverage / process · **Low** – traceability.
Impact counts cover the whole BR1 delivery (all polarities) unless stated.

| ID | Defect | Severity | Entry modes | Sample evidence (file : line) | Impact (TCs / files) | Spec reference | Expected | Owner |
|---|---|---|---|---|---|---|---|---|
| **D-01** | Terminal Identifier State Code (positions 3–4) is not a US state: `72` Yukon (general, 1,516 files), `57` Armed Forces Americas (Petroleum attended, 247), `67` Northwest Territories (Hospitality, 52), `68` Ontario (MCC 6211, 15) | High | All 8 | `TD-TC-020705.json:9` `JX72948216050257001` | 1,530 / 1,843 | E102 p.417; App. D p.514–517; conflicts with 5F2A / 9F1A `0840` | US ANSI code consistent with the merchant (only `26` Michigan on Petroleum unattended is valid); final TID from BUYPASS / client (p.417 *"must be assigned by … BUYPASS"*) | Generator / Client |
| **D-02** | Static EMV chip data: same 9F26 cryptogram, 9F36 ATC, 9A date `260101`, 95 TVR, 9F10 IAD, 82 AIP in every EMV file; 9F37 reused up to 96× | High | EMV Contact, EMV Contactless | `TD-TC-020705.json:54` | 539 / 548 of 550 EMV files | E190 p.478 *"exact values that were present on the card to terminal interface"* | Card- or simulator-generated chip data per transaction, from the client test card / EMV simulator | Generator / Client |
| **D-03** | Contactless EMV data reuses the contact template (9F35, 9F33, 82, 9F34, 9F10 identical) | Medium | EMV Contactless | `TD-TC-020729.json:54` | 198 / 201 | E190 p.478; 10.14.1 p.159 (contact vs contactless) | Contactless-kernel values | Generator |
| **D-04** | Online-PIN CVM (`9F34 420300`) with E33 empty | High | EMV Contact, EMV Contactless | `TD-TC-020984.json:16` | 4 / 4 | p.162; E33 p.382 | DUKPT KSN + PIN block in E33 (client key), or change CVM | Generator / Client |
| **D-05** | E33 = literal text `PIN` | High | All 8 | `TD-TC-020974.json:16` | 20 / 20 (10 positive) | E33 p.382 | Valid KSN + PIN block from client DUKPT key; else expect decline | Generator / Client |
| **D-06** | "Optional Segment 100" TCs: filler Cash, Approval Number, PIN `16`, Fuel / Tax / Pump, Local Date on Auth Only, expected `approved` | High | 8 entry modes (1 TC each) | `TD-TC-020989.json` lines 16–24 | 8 / 8 | p.160 (no MC credit cashback), E5 p.368, E49 p.225, E33 p.382 | Populate only fields valid for the transaction, with realistic values; otherwise expect decline | Generator / Test design |
| **D-07** | `<AWAITING:…>` client inputs in Seg 111 tables | Critical (blocked) | All | `TD-TC-018696.json` Table 006 | 440 / 440 | p.246; Appendix I | Client values; recompute Seg 111 length | Client |
| **D-08** | Contactless Mobile (`82`) has no NFC / token / wallet / Table 030 data | High | Contactless Mobile | `TD-TC-020876.json` | 185 / 224 | p.142; p.157; Seg 123 p.267; Table 030 p.568 | SME decision on message composition, then add the data | SME / Generator |
| **D-09** | Contactless magstripe (`91`) cards carry chip service code `201` on a hybrid chip terminal (031 = `12`) | Medium (REVIEW) | Contactless MSR | `TD-TC-020779.json:15` | 178 / 179 | App. J p.638; Table 031 p.569; p.162 | SME / network decision; use a non-chip contactless card profile or remodel | SME |
| **G-01** | Chip Fallback modelled only as `79`; swiped fallback `80` never tested | Medium | Chip Fallback | TC-020827 (Table 005 `791`) | 174 TCs, 0 with `80` | p.162 *"Always send the Fallback Entry Mode of '80'"* | Add `80` fallback TCs (chip card, Track 2, service code `2xx`) | Test design |
| **G-02** | Keyed follow-on E12 changes format: original `0131` (MMYY) → reversal `3101` (YYMM) | Medium (open question) | Manual, Chip Fallback, COF | `TD-TC-023386.step2.reversal.json:15` | 58 files (positive TCs) | p.372 (keyed MMYY; retries *"use the same credentials"*) vs p.81 (truncated Track 2) | Confirm with BUYPASS (Q-01) | SME |
| **G-03** | Positive multi-leg TCs: follow-on legs have no expected response (tier `FLAG`, code `null`) | Medium | All | TC-023308 leg 2 | 158 TCs | TC objective "→ approved"; response codes p.403 | Assert the follow-on response code (e.g. reversal approved) | Generator |
| **G-04** | TC leg message names "Purchase Reversal" / "Time-out Reversal" / "Mail/Phone Reversal" vs TD message "Financial Transaction Request" | Low | All | TC-023308 leg 2 | 114 files (positive TCs) | 11.1 (message types) | Align the TC leg message with the TD message type; keep the transaction type separately | Generator |
| **G-05** | TC self-verification `PASS` on all 1,724 host TCs, including those affected by D-01 – D-09 | Medium | All | all sampled TCs | 1,724 TCs | – | Add the D-01 – D-06 checks to generator verification | Generator |

---

## 9. Defect × Entry-mode Matrix

| | EMV Contact | EMV Contactless | Magstripe | Contactless MSR | Manual | Chip Fallback | COF | Contactless Mobile |
|---|---|---|---|---|---|---|---|---|
| D-01 Terminal ID state | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| D-02 Static EMV data | ✔ | ✔ | | | | | | |
| D-03 Contact template on contactless | | ✔ | | | | | | |
| D-04 Online PIN, no E33 | ✔ | ✔ | | | | | | |
| D-05 E33 = `PIN` | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| D-06 Optional-field filler | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| D-07 Awaiting client input | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| D-08 No NFC / token data | | | | | | | | ✔ |
| D-09 Chip card on `91` | | | | ✔ | | | | |
| G-01 No `80` fallback | | | | | | ✔ | | |
| G-02 Keyed follow-on expiry | | | | | ✔ | ✔ | ✔ | |
| G-03 Follow-on expectation | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| G-04 Leg message label | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |

---

## 10. What Conforms to the Specification

Verified on the 40 sampled TCs and, unless noted, by script across all positive BR1 files:

- **Message structure:** E55 `ATL105`; E63 = segments present (all files).
- **Segment lengths:** Seg 100 (17 fields + 17 separators), Seg 111 (tables + 3 separators, p.246) and Seg 130 recompute exactly in every positive file. The only exceptions are values that depend on runtime placeholders.
- **Prompt Codes:** card type `020`. Transaction type matches the leg in every positive file: `0`, `3`, `8`, `Z`, `S` for Auth Only cancellation (p.85), `7`, `U`, `6`, `B`, `C`, `E`, `A`, and CAT `4` / `5` on unattended petroleum terminals.
- **Card data:**
  - PANs are 16-digit, Luhn-valid and in the Mastercard range.
  - Track 2 is `YYMM` + service code + discretionary data, and magstripe `90` cards are magstripe-only (`101`).
  - Keyed cards use MMYY (p.372).
  - Expired dates appear only in negative / boundary TCs.
- **Follow-on linkage:** Sequence Number, amount, PAN and Terminal ID are identical to the original. Follow-ups use truncated Track 2 (p.81), `90 → 02` (App. J note 1), and carry the Approval Number placeholder on reversal / cancellation and none on TOR. No EMV data appears on reversals (p.161). All 145 positive follow-on legs pass.
- **Sequence Numbers:** 6 digits, and unique per terminal across all originals in the delivery.
- **EMV structure:** E187 (25 digits), E188 `001`, E189 includes the BCD prefix, AID `A0000000041010`, no tags 5A / 57, 9F02 = amount, 5F34 = E188, currency / country `0840`, E191 / E192 / E118 `EMVYES`. All Interlink D-03 / D-04 issues are fixed.
- **Tables:** Table 030 is present on every EMV and every COF file (p.568), so Interlink D-08 is fixed. Table 031 `12` is constant (p.569). Table 005 matches the TC entry mode on every leg.
- **Scenario selection:** Manual and COF are allowed for MC credit (p.81, App. J note 2). Auth Only → Purchase completion is correctly modelled as a negative (README "forbidden for this BR").
- **Delivery hygiene:** every test data file maps to a catalog TC.

---

## 11. Open Questions

| # | Question | Context |
|---|---|---|
| Q-01 | For a keyed original (`01`, `79`, `10`), should follow-on E12 repeat the MMYY expiry or send truncated Track 2 YYMM? | G-02; p.372 vs p.81 |
| Q-02 | Is `91` contactless magstripe with a chip (`2xx`) card on a hybrid contactless-chip terminal a valid MasterCard scenario, or should it be EMV contactless `07`? | D-09 |
| Q-03 | Which message composition (Seg 123, Table 030, Table 032 sub-tables) is required for Contactless Mobile `82` on MasterCard credit? | D-08; pending_sme |
| Q-04 | Which Terminal Identifiers (device type, state code, merchant number) will BUYPASS assign for the test merchants? | D-01; p.417 |
| Q-05 | Will EMV chip data be produced by a card simulator / test card so that 9F26 / 9F36 / 9F37 are real per transaction? | D-02, D-03 |
| Q-06 | Should Table 030 terminal type `01` be used for petroleum unattended (Appendix Q `07` fuel machine) and MOTO (`19` call center)? | REVIEW only; values valid but generic |

---

## 12. Not Covered by This Report

| Area | Volume | Note |
|---|---|---|
| `data_element_validation\` (shared BR) | 1,029 TCs, 1,015 files (807 negative, 183 boundary, 39 positive) | A quick scan shows the same patterns: state code `72` (297 files) and `57` (65); static 9F26 in 383 EMV files. A detailed review is needed because most TCs are deliberate field violations |
| `terminal_and_host_operations\` (shared BR) | 47 TCs, 42 files | Not reviewed |
| Device-level TCs (BR1) | 137 TCs, no test data | No host message – not applicable to test data validation |
| Response / expected-result content beyond response codes | – | Only the request test data and the asserted response code were checked |

---

## 13. Recommendations

1. **Fix D-01 in the generator.** Derive the Terminal Identifier state code from a valid US ANSI code (App. D) consistent with 9F1A `0840`, and replace it with BUYPASS-assigned TIDs when they are available.
2. **Replace the static EMV template (D-02, D-03).** Generate chip data per transaction from the client test card / EMV simulator, with separate contact and contactless profiles.
3. **Correct the positive TCs that cannot be approved (D-04, D-05, D-06).** Either supply valid values (DUKPT PIN block, realistic optional fields with no MC cashback and no Approval Number on new requests), or reclassify them as negatives with a decline expectation.
4. **Obtain the outstanding client inputs (D-07)** and recompute the Seg 111 lengths. Get SME decisions for Contactless Mobile (D-08) and the `91` card profile (D-09).
5. **Close the coverage and catalog gaps:**
   - Add `80` fallback TCs (G-01).
   - Assert follow-on leg responses (G-03).
   - Align leg message labels (G-04).
   - Add the checks in this report to the generator's self-verification (G-05).
6. **Next step:** review `data_element_validation\` and `terminal_and_host_operations\` in a separate report, once this report is accepted.
