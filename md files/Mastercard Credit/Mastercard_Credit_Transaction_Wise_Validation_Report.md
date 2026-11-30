# ATL105 Mastercard Credit – Transaction-wise Test Data Validation Report

| Item | Value |
|---|---|
| Product / program | BUYPASS ATL105 – **Mastercard Credit** (Card Type `020` Credit – Appendix E p.521) |
| Specification | BUYPASS Platform ATL105 Message Format Specifications **2026-4** (October 09, 2026) – `regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf` (text: `extracted_text_new.txt`) |
| Delivery reviewed | `C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Downloads\mastercard_credit_new\` |
| Test case catalog | `test_cases\test_cases.jsonl` – **2,129 TCs** (1,993 host + 136 device) |
| Test data | `test_data\` – **2,422 files** for 1,990 TCs |
| Grouping | Transaction type of each TC's first leg, as in `test_cases_by_transaction_type.xlsx`. The workbook was locked during the review (open in another process), so the same grouping was rebuilt from `test_cases.jsonl` |
| Review type | QA validation. **5 TCs per transaction type** (4 positive + 1 negative) were checked field by field against ATL105. Every check was then run as a script over all 2,422 test data files to count each defect's impact. Page numbers are 2026-4 PDF page numbers |
| Scope | 12 transaction types → **56 test cases, 77 test data files**. Account Verification has only 1 TC (negative). 184 device / no-host-message TCs have no test data and are out of scope |
| Validation date | 2026-11-17 |
| Overall result | **56 / 56 sampled TCs FAIL.** 12 test-data defects (D-01 – D-12) and 5 catalog gaps (G-01 – G-05) |

---

## Contents

1. Overview by transaction type
2. Executive summary
3. Validation approach
4. Test case review summary (56 TCs)
5. Baseline field verdicts
6. Findings by transaction type
7. Consolidated defect log
8. Traceability – where each check and finding can be validated
9. Defect × transaction-type matrix
10. What conforms to the specification
11. Open questions
12. Recommendations

---

## 1. Overview by Transaction Type

| # | Transaction type (first leg) | Prompt Code (App. G p.545–546) | Catalog TCs | Positive / Negative | Sampled (Pos + Neg) | Result |
|---|---|---|---|---|---|---|
| 1 | Purchase/Capture | `0` (CAT `4`) | 320 | 232 / 88 | 4 + 1 | 5 FAIL |
| 2 | Authorization Only | `3` (CAT `5`) | 1,380 | 1,229 / 151 | 4 + 1 | 5 FAIL |
| 3 | Merchandise Return | `7` | 103 | 64 / 39 | 4 + 1 | 5 FAIL |
| 4 | Mail/Phone Purchase | `6` | 47 | 25 / 22 | 4 + 1 | 5 FAIL |
| 5 | Mail/Phone Authorization Only | `B` | 28 | 14 / 14 | 4 + 1 | 5 FAIL |
| 6 | Balance Inquiry | `E` | 11 | 10 / 1 | 4 + 1 | 5 FAIL |
| 7 | Account Verification | `A` | 1 | 0 / 1 | 0 + 1 | 1 FAIL |
| 8 | Purchase Reversal | `8` | 7 standalone (+28 positive as 2nd leg) | 0 / 7 | 4 + 1 | 5 FAIL |
| 9 | Time-out Reversal | `Z` | 14 standalone (+44 as 2nd leg) | 0 / 14 | 4 + 1 | 5 FAIL |
| 10 | Cancellation (Auth Only reversal) | `S` | 24 standalone (+31 as 2nd leg) | 0 / 24 | 4 + 1 | 5 FAIL |
| 11 | Void of a Merchandise Return | `U` | 7 standalone (+18 as 2nd leg) | 0 / 7 | 4 + 1 | 5 FAIL |
| 12 | Mail/Phone Reversal | `C` | 3 standalone (+5 as 2nd leg) | 0 / 3 | 4 + 1 | 5 FAIL |
| – | Device / no host message | – | 184 | – | – | Out of scope |
| | **Total** | | **2,129** | | **44 + 12 = 56** | **56 FAIL** |

For the five follow-on types (8–12), the standalone TCs are all negatives, for example *"… with no original transaction"*. The positives were therefore sampled from flows in which the type is the 2nd leg, for example Purchase → Purchase Reversal.

Catalog status: needs_client_input 861 · ready 619 · requires_review 363 · pending_sme 283 · blocked_no_test_data 3.

---

## 2. Executive Summary

Each point below ends with a **bold traceability line**:
- **Spec** = section / element / appendix in ATL105 2026-4, PDF page [printed page label].
- **TD** = example test data file : line in `...\mastercard_credit_new\test_data\`.
- **Ref** = the matching entry in section 8 (Traceability).

1. **The core message construction is correct for every transaction type.** In all 56 sampled TCs:
   - Prompt Codes are right per leg (`0`, `3`, `7`, `6`, `B`, `E`, `A`, `8`, `Z`, `S`, `U`, `C` with Card Type `020`).
     **Traceability – Spec: Element No. 78 Prompt Code p.400 [13-60]; Appendix G p.545–546 [G-1 – G-2]; Appendix E p.521 [E-4] · TD: `TD-TC-040009.json:11` (`6`), `TD-TC-040133.step2.cancellation.json:11` (`S`) · Ref: §8.1 C-06**
   - Account Number, Track 2 and keyed MMYY expiry are correct.
     **Traceability – Spec: Element No. 2 p.363 [13-23]; Element No. 12 p.371–372 [13-31 – 13-32] · TD: `TD-TC-039814.json:14–15` (Track 2), `TD-TC-040608.json:15` (`0932` MMYY) · Ref: §8.1 C-08, C-09**
   - All segment lengths recompute exactly.
     **Traceability – Spec: §12.1 Standard Message Data Segment p.223 [12-6]; §12.10 Variable Information Data Segment p.246 [12-29]; §12.20 EMV Request Data Segment p.270–271 [12-53 – 12-54] · TD: line 7 (Seg 100 length) of every file, e.g. `TD-TC-039814.json:7` · Ref: §8.1 C-03, C-22, C-29**
   - Follow-on legs carry the original Sequence Number, amount, PAN and Terminal ID, use truncated Track 2, and follow `90 → 02`.
     **Traceability – Spec: Element No. 86 p.409 [13-69]; Element No. 5 p.368 [13-28]; §10.1.1.2 Track Support p.81 [10-2]; Appendix J note 1 p.638 [J-1] · TD: `TD-TC-039870.step1.purchase.json:22, 34` (`398701`, `901`) → `TD-TC-039870.step2.timeout-reversal.json:15, 22, 34` (`3206`, `398701`, `021`) · Ref: §8.1 C-10, C-16, C-17**
   - Table 030 is present on every file, with MOTO coded `2100`.
     **Traceability – Spec: Appendix I Table 030 p.568 [I-19]; Appendix Q Presentation Type `2100` p.696 [Q-7] · TD: `TD-TC-040009.json:44` (`0102100004`) · Ref: §8.1 C-25**
   - EMV `9C` = `20` on Merchandise Return.
     **Traceability – Spec: Element No. 190 EMV Chip Data p.478 [13-138]; Appendix R p.697 [R-1]; Appendix G `7` p.546 [G-2] · TD: `TD-TC-041113.json:54` (tag `9C 01 20`) · Ref: §8.1 C-31**
2. **Every file uses a Terminal Identifier State Code that is not a US state** (**D-01**). The codes are `72` Yukon (1,498 files), `57` Armed Forces Americas (355) and `67` / `68` / `76` Canada. This alone fails all 56 sampled TCs (1,649 TCs / 1,961 files).
   **Traceability – Spec: Element No. 102 Terminal Identifier p.417 [13-77] (*"State Code (Pos. Nos. 3–4) … ANSI® Code"*); Appendix D Valid State Codes p.514–517 [D-1 – D-4] (`72` Yukon p.517, `57` Armed Forces Americas p.516) · TD: `TD-TC-039814.json:9` (`JX72948216050257001`) · Ref: §8.1 C-05; §8.2 D-01**
3. **All EMV files carry the same static chip data** (**D-02**). One cryptogram `9F26 B4302C8AE8B7E91C` appears in 579 files, with the same ATC, date, TVR and IAD.
   **Traceability – Spec: Element No. 190 EMV Chip Data p.478 [13-138] (*"All data elements must contain the exact values that were present on the card to terminal interface"*) · TD: `TD-TC-039814.json:54` and `TD-TC-041113.json:54` (same `9F26`) · Ref: §8.1 C-31; §8.2 D-02**
4. **Negative TCs mostly cannot produce their intended decline:**
   - 67 of the 103 *"card issuer declines"* TCs use the **same PAN as an approved positive TC**, with the same amount (**D-03**). All 6 sampled issuer-decline negatives do this.
     **Traceability – Spec: Element No. 83 Response Code p.403–404 [13-63 – 13-64] (`0` / `2` approved vs `1` declined for the same request) · TD: `TD-TC-040035.json:14, 19` = `TD-TC-040009.json:14, 19` (PAN `5134086264881704`, `1500`); `TD-TC-041186.json:14` = `TD-TC-041183.json:14` · Ref: §8.2 D-03**
   - 28 *"no original transaction"* Reversal, Cancellation, Void and MOTO Reversal negatives also omit the required Approval Number. Each one breaks two rules, so the reason for the decline is ambiguous (**D-04**).
     **Traceability – Spec: Element No. 5 Approval Number p.368 [13-28] (*"Required on reversals for matching information to the original purchase"*); §10.1.2.2 p.85 [10-6] · TD: `TD-TC-041290.json:23` (`ApprovalNumber` empty) · Ref: §8.1 C-17; §8.2 D-04**
5. **Several positive TCs model scenarios their data does not support:**
   - **Offline PIN** is named on keyed, fallback, magstripe and mail/phone TCs. Offline PIN exists only on EMV chip (p.162) (**D-05**, 41 TCs).
     **Traceability – Spec: §10.14.3 EMV PIN Processing p.162 [10-83] (*"Offline PIN … exclusive to EMV card transactions"*); Appendix J p.638 [J-1] · TD: `TD-TC-040029.json` identical to `TD-TC-040009.json`; `TD-TC-041181.json` (keyed `011`, no PIN, no EMV) · Ref: §8.1 C-13; §8.2 D-05**
   - **AVS** TCs have no AVS request data, or a Table 003 still awaiting input, and none expect AVS response codes `3` / `4` (p.404) (**D-06**, 20 TCs).
     **Traceability – Spec: §10.1.3 Address Verification Service p.86 [10-7]; Appendix I Table 003 p.554 [I-5]; Table 043 p.584 [I-35]; Element No. 83 codes `3` / `4` p.404 [13-64] · TD: `TD-TC-040030.json:32, 37, 42` (only Tables 005 / 031 / 030); `TD-TC-040118.json` (Table 003 `<AWAITING>`) · Ref: §8.1 C-27, C-28; §8.2 D-06**
   - E33 contains the text `PIN` (**D-07**).
     **Traceability – Spec: Element No. 33 Encrypted PIN Block Data p.382 [13-42] (KSN 16–20 bytes + 16-byte PIN block) · TD: `TD-TC-040111.json:16` (`"PIN"`) · Ref: §8.1 C-12; §8.2 D-07**
   - "Optional fields" TCs are filled with junk values (**D-08**).
     **Traceability – Spec: §10.14.1 p.160 [10-81] (no cashback on MasterCard credit); Element No. 5 p.368 [13-28] (Approval Number = preauthorized); §12.1 field 16 p.225 [12-8] (Local Date only on preauthorized); Element No. 33 p.382 [13-42] · TD: `TD-TC-040126.json:16, 21, 23, 24` (PIN `16`, Cash `1`, Approval `J38FQA`, Local Date) · Ref: §8.1 C-12, C-14, C-17, C-20; §8.2 D-08**
   - Online-PIN CVM is sent without a PIN block (**D-09**).
     **Traceability – Spec: §10.14.3 p.162 [10-83] (online PIN is sent to the issuer); Element No. 33 p.382 [13-42] · TD: `TD-TC-039831.json`, `TD-TC-039855.json`, `TD-TC-040121.json`, `TD-TC-040235.json` (EMV tag `9F34 = 420300`, line 16 empty) · Ref: §8.1 C-13; §8.2 D-09**
6. **Coverage and catalog gaps:**
   - Merchandise Return and Balance Inquiry positives assert **no expected response**, and 126 positive flows leave their follow-on legs unasserted (**G-02**).
     **Traceability – Spec: Element No. 83 Response Code p.403–404 [13-63 – 13-64] · TC: `test_cases\test_cases.jsonl` → TC-041113 `tx_legs[0].expect` (tier `FLAG`, response_code null); TC-039821 `tx_legs[1].expect` · Ref: §8.2 G-02**
   - Chip Fallback is modelled only as `79`; the swiped fallback `80` is never tested (**G-03**).
     **Traceability – Spec: §10.14.4 EMV Fallback Transaction Processing p.162 [10-83] (*"Always send the Fallback Entry Mode of '80'"*); Appendix J p.638 [J-1] · TD: Table 005 `791` in every Chip Fallback file, e.g. `TD-TC-040722.json` · Ref: §8.1 C-34; §8.2 G-03**
7. **Client inputs:** only **62 TCs** still contain `<AWAITING:…>` values (**D-12**).
   **Traceability – Spec: §12.10 Variable Information Data Segment p.246 [12-29]; Appendix I p.550 [I-1] · TD: `TD-TC-040118.json` (Table 003 `<AWAITING:VariableInformation[4]>`) · Ref: §8.2 D-12**

---

## 3. Validation Approach

### 3.1 Sampling

For each transaction type: **4 positive TCs plus 1 negative TC.**
- The positives were chosen from `ready` TCs first, rotating the entry mode across types so all 8 entry modes are represented.
- The negative was the first non-context negative of the type, or a petroleum one where no other existed.
- Mail/Phone and Balance Inquiry exist only for keyed / COF / few entry modes, so their samples repeat an entry mode.

### 3.2 What was checked (per leg)

| Area | Checks | Spec reference |
|---|---|---|
| Data Section 1 | E55 `ATL105`; E63 = segments present | E63 p.395 |
| Segment 100 | 17 fields, format and length, Segment Length recomputed (+17 separators) | 12.1 p.223–225; E2 p.363, E5 p.368, E12 p.371–372, E17 p.375, E33 p.382, E49 p.388, E58 p.393, E78 p.400, E86 p.409, E102 p.417, E121 p.440 |
| Prompt Code | Transaction Type matches the leg's transaction type; Card Type `020` | App. G p.545–546; App. E p.521 |
| Segment 111 | Table 005 vs entry mode (App. J p.638), Table 030 (p.568, App. Q p.690–696), Table 031 (p.569), Table 003 / 043 for AVS (p.423–428); Segment Length (+3 separators, p.246) | 12.10 p.246 |
| Segment 130 | E187–E192, E118, TLV decode (AID, no 5A / 57, 9F02 = amount, 9C per type, 5F34, 5F2A / 9F1A, cryptogram uniqueness) | p.476–480, App. R p.697, App. T p.701 |
| Transaction-type rules | Supported credit transactions; Auth Only reversal = `S`; Approval Number on reversals; AVS response codes; Balance Inquiry without amount; offline / online PIN | p.81–86, p.160–162, E5 p.368, p.404 |
| Flow rules | Sequence Number, amount, PAN, Terminal ID identical to the original; follow-on entry mode; truncated Track 2 | p.84–85, p.409, App. J note 1 |
| Negative intent | The data contains the intended violation and nothing else wrong | TC name / tc_type |
| TC integrity | Expected response per leg; message labels; status | TC catalog |

### 3.3 Verdicts

**PASS** – conforms · **FAIL** – violates ATL105 or the TC's own objective · **BLOCKED** – client input outstanding · **REVIEW** – runtime / SME / network decision · **N/A** – conditional field correctly absent.

---

## 4. Test Case Review Summary

| # | Transaction type | Pol. | TC ID | Display ID | Entry mode | Test case | TD files | Status | Result | Defects / gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Purchase/Capture | Pos | TC-039814 | BR1_TS1_TC7 | EMV Contact `05` | EMV Contact Chip Purchase/Capture → approved | 1 | ready | FAIL | D-01, D-02 |
| 2 | Purchase/Capture | Pos | TC-039838 | BR1_TS2_TC3 | EMV Contactless `07` | EMV Contactless Chip Purchase/Capture → approved | 1 | ready | FAIL | D-01, D-02 |
| 3 | Purchase/Capture | Pos | TC-039862 | BR1_TS3_TC2 | Magstripe `90` | Magnetic Stripe Purchase/Capture → approved | 1 | ready | FAIL | D-01 |
| 4 | Purchase/Capture | Pos | TC-039888 | BR1_TS4_TC1 | Contactless MSR `91` | Contactless Magnetic Stripe Purchase/Capture → approved | 1 | ready | FAIL | D-01, D-10 |
| 5 | Purchase/Capture | Neg | TC-039959 | BR1_TS6_TC24 | Chip Fallback `79` | Chip Fallback Purchase/Capture (card issuer declines) → declined | 1 | ready | FAIL | D-01, D-03, G-03 |
| 6 | Authorization Only | Pos | TC-040608 | BR1_TS15_TC2 | Manual `01` | Manual / Keyed Authorization Only → approved | 1 | ready | FAIL | D-01 |
| 7 | Authorization Only | Pos | TC-040722 | BR1_TS16_TC1 | Chip Fallback `79` | Chip Fallback Authorization Only → approved | 1 | ready | FAIL | D-01, G-03 |
| 8 | Authorization Only | Pos | TC-040837 | BR1_TS17_TC4 | COF `10` | Credential on File Authorization Only → approved | 1 | ready | FAIL | D-01 |
| 9 | Authorization Only | Pos | TC-040959 | BR1_TS18_TC1 | Contactless Mobile `82` | Contactless Mobile Commerce Device Authorization Only → approved | 1 | pending_sme | FAIL | D-01, D-11 |
| 10 | Authorization Only | Neg | TC-040822 | BR1_TS16_TC101 | Chip Fallback `79` | Chip Fallback Authorization Only (card issuer declines) → declined | 1 | ready | FAIL | D-01, D-03, G-03 |
| 11 | Merchandise Return | Pos | TC-041113 | BR1_TS22_TC1 | EMV Contactless `07` | EMV Contactless Chip Merchandise Return → approved | 1 | ready | FAIL | D-01, D-02, G-02 |
| 12 | Merchandise Return | Pos | TC-041122 | BR1_TS23_TC1 | Magstripe `90` | Magnetic Stripe Merchandise Return → approved | 1 | ready | FAIL | D-01, G-02 |
| 13 | Merchandise Return | Pos | TC-041131 | BR1_TS24_TC1 | Contactless MSR `91` | Contactless Magnetic Stripe Merchandise Return → approved | 1 | ready | FAIL | D-01, D-10, G-02 |
| 14 | Merchandise Return | Pos | TC-041140 | BR1_TS25_TC1 | Manual `01` | Manual / Keyed Merchandise Return → approved | 1 | ready | FAIL | D-01, G-02 |
| 15 | Merchandise Return | Neg | TC-041157 | BR1_TS26_TC10 | Chip Fallback `79` | Chip Fallback Merchandise Return (card issuer declines) → declined | 1 | ready | FAIL | D-01, D-03, G-03 |
| 16 | Mail/Phone Purchase | Pos | TC-040009 | BR1_TS9_TC2 | Manual `01` | Manual / Keyed Mail/Phone Purchase → approved | 1 | ready | FAIL | D-01 |
| 17 | Mail/Phone Purchase | Pos | TC-040043 | BR1_TS10_TC1 | COF `10` | Credential on File Mail/Phone Purchase → approved | 1 | pending_sme | FAIL | D-01 |
| 18 | Mail/Phone Purchase | Pos | TC-040029 | BR1_TS9_TC22 | Manual `01` | Manual / Keyed Mail/Phone Purchase on a POS terminal with offline pin → approved | 1 | ready | FAIL | D-01, D-05 |
| 19 | Mail/Phone Purchase | Pos | TC-040030 | BR1_TS9_TC23 | Manual `01` | Manual / Keyed Mail/Phone Purchase (AVS or NVS or Both Information returned) → approved | 1 | ready | FAIL | D-01, D-06 |
| 20 | Mail/Phone Purchase | Neg | TC-040035 | BR1_TS9_TC28 | Manual `01` | Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined | 1 | ready | FAIL | D-01, D-03 |
| 21 | Mail/Phone Authorization Only | Pos | TC-041069 | BR1_TS19_TC1 | Manual `01` | Manual / Keyed Mail/Phone Authorization Only → approved | 1 | ready | FAIL | D-01 |
| 22 | Mail/Phone Authorization Only | Pos | TC-041093 | BR1_TS20_TC1 | COF `10` | Credential on File Mail/Phone Authorization Only → approved | 1 | pending_sme | FAIL | D-01 |
| 23 | Mail/Phone Authorization Only | Pos | TC-041082 | BR1_TS19_TC14 | Manual `01` | Manual / Keyed Mail/Phone Authorization Only on a POS terminal with offline pin → approved | 1 | ready | FAIL | D-01, D-05 |
| 24 | Mail/Phone Authorization Only | Pos | TC-041072 | BR1_TS19_TC4 | Manual `01` | Manual / Keyed Mail/Phone Authorization Only with Network Token Data Request sent → approved | 1 | ready | FAIL | D-01 |
| 25 | Mail/Phone Authorization Only | Neg | TC-041085 | BR1_TS19_TC17 | Manual `01` | Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined | 1 | ready | FAIL | D-01, D-03 |
| 26 | Balance Inquiry | Pos | TC-041180 | BR1_TS32_TC1 | Contactless MSR `91` | Contactless Magnetic Stripe Balance Inquiry on a POS terminal with offline pin → approved | 1 | ready | FAIL | D-01, D-05, D-10, G-02 |
| 27 | Balance Inquiry | Pos | TC-041181 | BR1_TS33_TC1 | Manual `01` | Manual / Keyed Balance Inquiry on a POS terminal with offline pin → approved | 1 | ready | FAIL | D-01, D-05, G-02 |
| 28 | Balance Inquiry | Pos | TC-041182 | BR1_TS34_TC1 | Chip Fallback `79` | Chip Fallback Balance Inquiry on a POS terminal with offline pin → approved | 1 | ready | FAIL | D-01, D-05, G-02, G-03 |
| 29 | Balance Inquiry | Pos | TC-041183 | BR1_TS35_TC1 | COF `10` | Credential on File Balance Inquiry → approved | 1 | pending_sme | FAIL | D-01, G-02 |
| 30 | Balance Inquiry | Neg | TC-041186 | BR1_TS35_TC4 | COF `10` | Credential on File Balance Inquiry (card issuer declines) → declined | 1 | pending_sme | FAIL | D-01, D-03 |
| 31 | Account Verification | Neg | TC-040496 | BR1_TS13_TC205 | Magstripe `90` | Magnetic Stripe Account Verification (not supported for this card) → declined (to confirm) | 1 | ready | FAIL | D-01 |
| 32 | Purchase Reversal | Pos | TC-039943 | BR1_TS6_TC8 | Chip Fallback `79` | Chip Fallback Purchase/Capture, then Purchase Reversal → approved | 2 | ready | FAIL | D-01, G-02, G-03, G-04 |
| 33 | Purchase Reversal | Pos | TC-039968 | BR1_TS7_TC10 | COF `10` | Credential on File Purchase/Capture, then Purchase Reversal → approved | 2 | ready | FAIL | D-01, G-02, G-04 |
| 34 | Purchase Reversal | Pos | TC-039992 | BR1_TS8_TC8 | Contactless Mobile `82` | Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved | 2 | pending_sme | FAIL | D-01, D-11, G-02 |
| 35 | Purchase Reversal | Pos | TC-039821 | BR1_TS1_TC14 | EMV Contact `05` | EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | 2 | ready | FAIL | D-01, D-02, G-02 |
| 36 | Purchase Reversal | Neg | TC-041290 | BR1_TS152_TC2 | Chip Fallback `79` | Petroleum · attended POS Chip Fallback Purchase Reversal with no original transaction → declined | 1 | needs_client_input | FAIL | D-01, D-04, G-03 |
| 37 | Time-out Reversal | Pos | TC-039870 | BR1_TS3_TC10 | Magstripe `90` | Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | 2 | ready | FAIL | D-01, G-02 |
| 38 | Time-out Reversal | Pos | TC-039896 | BR1_TS4_TC9 | Contactless MSR `91` | Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | 2 | ready | FAIL | D-01, D-10, G-02 |
| 39 | Time-out Reversal | Pos | TC-039920 | BR1_TS5_TC9 | Manual `01` | Manual / Keyed Purchase/Capture, then Time-out Reversal → approved | 2 | ready | FAIL | D-01, G-02, G-04 |
| 40 | Time-out Reversal | Pos | TC-039944 | BR1_TS6_TC9 | Chip Fallback `79` | Chip Fallback Purchase/Capture, then Time-out Reversal → approved | 2 | ready | FAIL | D-01, G-02, G-03, G-04 |
| 41 | Time-out Reversal | Neg | TC-039946 | BR1_TS6_TC11 | Chip Fallback `79` | Chip Fallback Time-out Reversal with no original transaction → declined (to confirm) | 1 | ready | FAIL | D-01, G-03 |
| 42 | Cancellation | Pos | TC-040912 | BR1_TS17_TC79 | COF `10` | Credential on File Authorization Only, then Cancellation → approved | 2 | ready | FAIL | D-01, G-02, G-04 |
| 43 | Cancellation | Pos | TC-041025 | BR1_TS18_TC67 | Contactless Mobile `82` | Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved | 2 | pending_sme | FAIL | D-01, D-11, G-02 |
| 44 | Cancellation | Pos | TC-040133 | BR1_TS11_TC74 | EMV Contact `05` | EMV Contact Chip Authorization Only, then Cancellation → approved | 2 | ready | FAIL | D-01, D-02, G-02 |
| 45 | Cancellation | Pos | TC-040247 | BR1_TS12_TC70 | EMV Contactless `07` | EMV Contactless Chip Authorization Only, then Cancellation → approved | 2 | ready | FAIL | D-01, D-02, G-02 |
| 46 | Cancellation | Neg | TC-041497 | BR1_TS159_TC8 | Chip Fallback `79` | Petroleum · attended POS Chip Fallback Cancellation (not allowed here) → declined | 1 | needs_client_input | FAIL | D-01, D-04, G-03 |
| 47 | Void of a Merchandise Return | Pos | TC-041171 | BR1_TS28_TC4 | Contactless Mobile `82` | Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved | 2 | pending_sme | FAIL | D-01, D-11, G-02 |
| 48 | Void of a Merchandise Return | Pos | TC-041107 | BR1_TS21_TC6 | EMV Contact `05` | EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | 2 | requires_review | FAIL | D-01, D-02, G-02 |
| 49 | Void of a Merchandise Return | Pos | TC-041116 | BR1_TS22_TC4 | EMV Contactless `07` | EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | 2 | requires_review | FAIL | D-01, D-02, G-02 |
| 50 | Void of a Merchandise Return | Pos | TC-041125 | BR1_TS23_TC4 | Magstripe `90` | Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | 2 | ready | FAIL | D-01, G-02 |
| 51 | Void of a Merchandise Return | Neg | TC-041564 | BR1_TS166_TC2 | Chip Fallback `79` | Petroleum · attended POS Chip Fallback Void of a Merchandise Return with no original transaction → declined | 1 | needs_client_input | FAIL | D-01, D-04, G-03 |
| 52 | Mail/Phone Reversal | Pos | TC-040014 | BR1_TS9_TC7 | Manual `01` | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | 2 | ready | FAIL | D-01, G-02, G-04 |
| 53 | Mail/Phone Reversal | Pos | TC-040048 | BR1_TS10_TC6 | COF `10` | Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved | 2 | pending_sme | FAIL | D-01, G-02, G-04 |
| 54 | Mail/Phone Reversal | Pos | TC-040020 | BR1_TS9_TC13 | Manual `01` | Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request | 3 | requires_review | FAIL | D-01, G-02, G-04 |
| 55 | Mail/Phone Reversal | Pos | TC-040053 | BR1_TS10_TC11 | COF `10` | Credential on File Mail/Phone Purchase (no response), then Mail/Phone Reversal → approved | 2 | pending_sme | FAIL | D-01, G-02, G-04 |
| 56 | Mail/Phone Reversal | Neg | TC-040018 | BR1_TS9_TC11 | Manual `01` | Manual / Keyed Mail/Phone Reversal with no original transaction → declined | 1 | ready | FAIL | D-01, D-04 |

All sampled host TCs carry generator self-verification `PASS` (G-05). **Without D-01, 7 TCs would be clean:** TC-039862, TC-040608, TC-040837, TC-040009, TC-041069, TC-041072 and the Account Verification negative TC-040496. TC-040043 and TC-041093 would also pass the test-data checks, but they are `pending_sme`.

---

## 5. Baseline Field Verdicts (all transaction types)

Line numbers refer to the test data JSON (identical layout in all files).

| Field (line) | Typical value | Spec expectation | Result |
|---|---|---|---|
| E55 / E63 (3–4) | `ATL105` / `02`–`03` | Fixed; = segments present (p.395) | PASS |
| Seg 100 Segment Length (7) | `089` track · `078` keyed / TOR · `084` reversal-type · `074`/`085` Balance Inquiry | Fields + 17 separators (p.223) | PASS (reversal values assume a 6-byte runtime Approval Number) |
| E44 Information Byte (8) | `0` | p.386 | PASS |
| E102 Terminal Identifier (9) | `JX72948216050257001` | Positions 3–4 = ANSI US State Code (p.417, App. D p.514–517) | **FAIL – `72` Yukon, Canada (D-01)** |
| E78 Prompt Code (10–13) | `<type>` + `020` | App. G / App. E | PASS for every leg |
| E2 Account Number (14) | `5158644613167836` | Required (p.224); Luhn-valid Mastercard | PASS |
| E12 (15) | Track 2 `311020127370826` · keyed `0932` · follow-on `3110` | p.371; keyed MMYY p.372; truncated Track 2 on follow-ups p.81 | PASS (keyed follow-ons: G-04) |
| E33 PIN (16) | `""` | Optional for credit (p.162, p.382) | PASS (D-07 / D-09 outside the sample) |
| E58 Nonfuel Amount (19) | `1500`; Balance Inquiry `""`; Petroleum `0` + Fuel `1500` | p.393 | PASS |
| E86 Sequence Number (22) | `398141` | 6 digits, same on follow-ons (p.409) | PASS |
| E5 Approval Number (23) | `""` originals / TOR; `<ApprovalNumber from step 1 response>` on `8`/`S`/`U`/`C` | p.368, p.85 | PASS / REVIEW (runtime) – **FAIL on "no original" negatives (D-04)** |
| E121 PAI (25) | `1` | Required (p.440) | PASS |
| Seg 111 Length | `042` (3 tables) / `078` (COF 6 tables) | + 3 separators (p.246) | PASS |
| Table 005 | `051`/`071`/`901`→`021`/`911`/`011`/`791`/`101`/`821` | App. J p.638 | PASS |
| Table 030 | `0100000004` POS · `0102100004` MOTO · `0100100004` COF | p.568; App. Q (`2100` = mail / telephone order p.696) | PASS (terminal type `04` ECR – REVIEW Q-05) |
| Table 031 | `12` | p.569 | PASS |

---

## 6. Findings by Transaction Type

### 6.1 Purchase/Capture (`0`) – 5 / 5 FAIL

| TC | Key evidence | Result |
|---|---|---|
| TC-039814 EMV Contact | `TD-TC-039814.json`: Prompt `0020`, Table 005 `051`, Seg 130 `0204`, E188 `001`, E118 `EMVYES`, AID `A0000000041010`, 9C `00`, 9F02 `000000001500` – correct. 9F26 `B4302C8AE8B7E91C`, 9F36 `01D0`, 9A `260101` are static (line 54) | FAIL – D-01, D-02 |
| TC-039838 EMV Contactless | As above with Table 005 `071`; the contact template is reused (9F35 `22`, 82 `5800`) | FAIL – D-01, D-02 |
| TC-039862 Magstripe | Track 2 `300510138259706`, service code `101` (magstripe-only) | FAIL – D-01 only |
| TC-039888 Contactless MSR | Track 2 `311020188692558`, service code **`201`** (chip card) on a hybrid terminal (031 `12`) | FAIL – D-01; D-10 REVIEW |
| TC-039959 **Neg** issuer declines | PAN `5198296970195595`, amount `1500`, keyed `1229`. This is an ordinary request; the PAN is also used by an approved positive TC, and no decline-trigger card or amount is present | FAIL – D-01, **D-03** |

### 6.2 Authorization Only (`3`) – 5 / 5 FAIL

| TC | Key evidence | Result |
|---|---|---|
| TC-040608 Manual | `3020`, `011`, E12 `0932` (MMYY), Seg 100 `078`; expected response `2` (p.403) | FAIL – D-01 only |
| TC-040722 Chip Fallback | `791`, E12 `0729` | FAIL – D-01 (G-03) |
| TC-040837 COF | `101`; Table 030 `0100100004` (card not present), 032 `08001C`, 049 `021C`, 056 `0904C101`; Seg 111 `078` | FAIL – D-01 only |
| TC-040959 Contactless Mobile | `821` + Track 2 only; no Segment 123 / token data | FAIL – D-01, D-11 |
| TC-040822 **Neg** issuer declines | PAN `5176689985215877` is also used by an approved positive TC | FAIL – D-01, D-03 |

### 6.3 Merchandise Return (`7`) – 5 / 5 FAIL

| TC | Key evidence | Result |
|---|---|---|
| TC-041113 EMV Contactless | `7020`; 9C = **`20`** (refund), correct; 9F02 = amount | FAIL – D-01, D-02, G-02 |
| TC-041122 / TC-041131 / TC-041140 | `7020` with `901` / `911` / `011`; fields correct | FAIL – D-01 (+D-10 on `91`), G-02 |
| All 4 positives | Expected response **tier FLAG, no response code**. ATL105 has no "Approved – Return" code in p.403–404; the oracle is undefined | G-02 |
| TC-041157 **Neg** issuer declines | Reuses an approved card | FAIL – D-01, D-03 |

### 6.4 Mail/Phone Purchase (`6`) – 5 / 5 FAIL

| TC | Key evidence | Result |
|---|---|---|
| TC-040009 Manual | `6020`, `011`, Table 030 `0102100004` (`2100` = mail / telephone order, App. Q p.696), E12 `1028` | FAIL – D-01 only |
| TC-040043 COF | `101` + COF tables, Table 030 `0102100004` | FAIL – D-01 (pending_sme) |
| TC-040029 "offline pin" | `TD-TC-040029.json` is **identical** to TC-040009: same PAN `5134086264881704`, no PIN, no EMV data. Offline PIN is *"exclusive to EMV card transactions"* (p.162), and a card-not-present mail order cannot carry it | FAIL – D-01, **D-05** |
| TC-040030 "AVS or NVS returned" | Seg 111 has only Tables 005 / 031 / 030 – **no Table 003 (AVS indicator / address) or Table 043 (postal code)** (p.423–428). It expects response `0`, but an AVS approval is `4` – *"Approved—Purchase/Capture with AVS"* (p.404) | FAIL – D-01, **D-06** |
| TC-040035 **Neg** issuer declines | Same PAN `5134086264881704` as the approved TC-040009 / 040029 / 040030 | FAIL – D-01, D-03 |

### 6.5 Mail/Phone Authorization Only (`B`) – 5 / 5 FAIL

| TC | Key evidence | Result |
|---|---|---|
| TC-041069 Manual / TC-041093 COF | `B020`, Table 030 `0102100004`; expected `2` | FAIL – D-01 only |
| TC-041082 "offline pin" | Identical to TC-041069 (PAN `5167557820382510`) | FAIL – D-01, D-05 |
| TC-041072 Network Token | Segment 153 `SegmentLengthIndicator 051`, data `00101916695895566197364200020042807004001Y` (length recomputes); E63 `03` | FAIL – D-01 only (token content REVIEW) |
| TC-041085 **Neg** issuer declines | Same PAN as the three approved positives above | FAIL – D-01, D-03 |

### 6.6 Balance Inquiry (`E`) – 5 / 5 FAIL

| TC | Key evidence | Result |
|---|---|---|
| All | `E020`; E58 empty; Seg 100 `074` keyed / `085` track; Balance Inquiry is a supported credit transaction (p.83) | PASS on the message |
| TC-041180 (`91`), TC-041181 (`01`), TC-041182 (`79`) "on a POS terminal with offline pin" | No chip, no PIN, no CVM data – offline PIN is impossible on contactless magstripe, keyed and fallback-to-manual (p.162) | FAIL – **D-05** |
| All 4 positives | Expected response tier FLAG, no code | G-02 |
| TC-041186 **Neg** issuer declines | Same PAN `5131977455679340` as the approved TC-041183 | FAIL – D-01, D-03 |

### 6.7 Account Verification (`A`) – 1 / 1 FAIL

TC-040496: `A020`, magstripe `901`, amount `1500`. Account Verification is not in the credit supported-transaction list (p.83), so an expected decline is correct (tier FLAG). Only **D-01** fails. Note: amount `1500` on an account verification (normally zero-amount, p.611) – REVIEW.

### 6.8 Purchase Reversal (`8`) – 5 / 5 FAIL

| TC | Step 1 → Step 2 | Result |
|---|---|---|
| TC-039821 EMV Contact | `0020` → `8020`; Sequence Number `398211` = `398211`; amount `1500`; E12 `290120151952004` → `2901`; E5 `<ApprovalNumber from step 1 response>`; no EMV data on the reversal (p.161) | Flow PASS – FAIL D-01, D-02; G-02 (reversal leg has no expected response) |
| TC-039943 Chip Fallback / TC-039968 COF | Linkage PASS; E12 `1127` → `2711` / `0328` → `2803` (MMYY → YYMM) | FAIL – D-01; G-02, G-04 |
| TC-039992 Contactless Mobile | Linkage PASS | FAIL – D-01, D-11; G-02 |
| TC-041290 **Neg** "no original transaction" | `8020`, **E5 empty** (line 23) – E5 is *"Required on reversals"* (p.368), so the TC breaks two rules | FAIL – D-01, **D-04** |

### 6.9 Time-out Reversal (`Z`) – 5 / 5 FAIL

| TC | Step 1 → Step 2 | Result |
|---|---|---|
| TC-039870 Magstripe | `0020` `901` → `Z020` `021` (App. J note 1); same Sequence Number; amount = requested (p.84); no E5; Seg 100 `078` | Flow PASS – FAIL D-01; G-02 |
| TC-039896 / TC-039920 / TC-039944 | Linkage PASS (`91` keeps `911`) | FAIL – D-01 (+D-10 / G-04); G-02 |
| TC-039946 **Neg** "TOR with no original" | `Z020`, unique Sequence Number `399461`, no E5 (correct for TOR) – the data isolates the intended rule | FAIL – D-01 only |

### 6.10 Cancellation (`S`) – 5 / 5 FAIL

| TC | Step 1 → Step 2 | Result |
|---|---|---|
| TC-040133 / TC-040247 / TC-040912 / TC-041025 | `3020` → **`S020`** (p.85 *"Transaction Type code 'S' to indicate cancellation"*); Approval Number and Sequence Number carried (p.85, p.409); amount equal | Flow PASS – FAIL D-01 (+D-02 EMV, D-11 mobile, G-04 COF); G-02 |
| TC-041497 **Neg** "Cancellation (not allowed here)" | Standalone `S020` at a petroleum terminal, no original, **E5 empty**; ATL105 allows credit Auth Only Reversal (p.85), so the rule the TC claims is unclear | FAIL – D-01, D-04; REVIEW Q-03 |

### 6.11 Void of a Merchandise Return (`U`) – 5 / 5 FAIL

| TC | Step 1 → Step 2 | Result |
|---|---|---|
| TC-041107 / TC-041116 / TC-041125 / TC-041171 | `7020` → `U020`; linkage PASS; `90` → `02` on void | Flow PASS – FAIL D-01 (+D-02 / D-11); G-02 (**both** legs have no expected response) |
| TC-041564 **Neg** "no original" | `U020`, E5 empty | FAIL – D-01, D-04 |

### 6.12 Mail/Phone Reversal (`C`) – 5 / 5 FAIL

| TC | Step 1 → Step 2 | Result |
|---|---|---|
| TC-040014 / TC-040020 / TC-040048 / TC-040053 | `6020` → `C020`; linkage PASS; Table 030 `0102100004` kept; TC-040020 adds a Totals Request (Seg 105) | Flow PASS – FAIL D-01; G-02, G-04 |
| TC-040018 **Neg** "no original" | `C020`, E5 empty | FAIL – D-01, D-04 |

### 6.13 Delivery-wide findings outside the sample

| ID | Evidence |
|---|---|
| D-07 | 40 TCs (20 positive *"… with Encrypted PIN Block Data = PIN → approved"*) have `"EncryptedPINBlockData": "PIN"`; E33 must be a 16–20-byte KSN + 16-byte PIN block (p.382). Example TC-040111 |
| D-08 | 8 *"Authorization Only with optional Standard Message Data Segment → approved"* TCs (e.g. TC-040126) send PIN `16`, Pump `1`, Fuel `1`, Tax `1`, **Cash `1`** (no MC credit cashback, p.160), **Approval Number** (makes the request preauthorized, p.368), Local Date (p.225); 9F02 `000000001503` ≠ E58 |
| D-09 | 4 TCs with 9F34 `420300` (online PIN) and empty E33 (p.162) |
| D-12 | 62 TCs still hold `<AWAITING:…>` values, including Table 003 on the "avs = true" TCs |

---

## 7. Consolidated Defect Log

Severity: **Critical** – blocks execution · **High** – violates a spec rule, or the TC cannot achieve its expected result · **Medium** – coverage / data quality / process · **Low** – traceability. Impact counts cover the whole delivery.

| ID | Defect | Severity | Transaction types | Sample evidence (file : line) | Impact (TCs / files) | Spec reference | Expected | Owner |
|---|---|---|---|---|---|---|---|---|
| **D-01** | Terminal Identifier State Code is not a US state: `72` Yukon (1,498 files), `57` Armed Forces Americas (355), `67` NWT (72), `68` Ontario (15), `76` Nunavut (10) | High | All | `TD-TC-039814.json:9` | 1,649 / 1,961 | E102 p.417; App. D p.514–517; vs 9F1A `0840` | Valid US ANSI code; BUYPASS-assigned TIDs | Generator / Client |
| **D-02** | Static EMV chip data (9F26, 9F36, 9A, 95, 9F10, 82) identical in every EMV file; contactless reuses the contact template | High | Purchase, Auth Only, Return, Balance Inquiry (EMV) | `TD-TC-039814.json:54` | 574 / 579 | E190 p.478 *"exact values that were present on the card to terminal interface"* | Per-transaction chip data from a test card / simulator | Generator / Client |
| **D-03** | *"Card issuer declines"* negatives use the same PAN and amount as an approved positive – nothing in the data triggers the decline | High | Purchase, Auth Only, Return, MOTO, Balance Inquiry | TC-039959 vs approved TC with PAN `5198296970195595`; TC-040035 vs TC-040009 | 67 of 103 | Negative TC design | Dedicated decline test card / amount trigger from the client | Client / Test design |
| **D-04** | *"No original transaction"* Reversal / Cancellation / Void / MOTO Reversal negatives also omit the required Approval Number – two violations in one TC (same pattern on the *"not allowed here"* TC-041497) | Medium | `8`, `S`, `U`, `C` | `TD-TC-041290.json:23` | 28 (+1) | E5 p.368 *"Required on reversals"*; p.85 | Populate a plausible Approval Number so only "no original" is tested | Generator |
| **D-05** | "Offline PIN" named on non-EMV (keyed `01`, fallback `79`, magstripe `90`/`91`) and Mail/Phone TCs; data identical to the plain TC | High | Purchase 11, Return 11, Auth Only 9, Balance Inquiry 6, MOTO Purchase 2, MOTO Auth Only 2 | `TD-TC-040029.json` = `TD-TC-040009.json` | 41 | p.162 *"Offline PIN … exclusive to EMV card transactions"* | Restrict to EMV `05`/`07` with 9F34 offline-PIN CVM; retire for MOTO | Generator / Test design |
| **D-06** | AVS TCs: 12 have no AVS request data (Tables 003 / 043); 8 have Table 003 `<AWAITING>`; all expect `0` / `2` instead of `4` / `3` | High | Auth Only 16, MOTO Purchase 2, MOTO Auth Only 2 | `TD-TC-040030.json` Seg 111 | 20 | p.86; Tables 003 / 043 p.423–428; response codes `3` / `4` p.404 | AVS data in Seg 111; expect `3` (Auth Only) / `4` (Purchase) | Generator / Client |
| **D-07** | E33 = literal `PIN` | High | Auth Only (all entry modes) | TC-040111 line 16 | 40 / 40 | E33 p.382 | Valid KSN + PIN block, or expect decline | Generator / Client |
| **D-08** | "Optional Seg 100" TCs filled with filler values (Cash, Approval Number, PIN `16`, Fuel / Tax / Pump, Local Date) yet expect approval | High | Auth Only | TC-040126 lines 16–24 | 8 / 8 | p.160, p.368, p.225, p.382 | Realistic values valid for the transaction | Generator |
| **D-09** | Online-PIN CVM (`9F34 420300`) with empty E33 | High | Auth Only, Purchase (EMV) | 4 TCs | 4 / 4 | p.162; E33 p.382 | PIN block, or change CVM | Generator / Client |
| **D-10** | Contactless magstripe `91` with chip service code `201` on a hybrid chip terminal | Medium (REVIEW) | All with `91` | `TD-TC-039888.json:15` | 231 / 232 | App. J p.638; Table 031 p.569 | SME / network decision | SME |
| **D-11** | Contactless Mobile `82`: Track 2 only, no Segment 123 / token data (Table 030 now present) | High | All with `82` | `TD-TC-040959.json` | 238 / 277 | p.142, p.157, Seg 123 p.267 | SME-defined composition | SME / Generator |
| **D-12** | `<AWAITING:…>` client inputs | Critical (blocked) | Various | Table 003 on "avs = true" TCs | 62 / 62 | p.246; Appendix I | Client values | Client |
| **G-01** | TC leg message labels ("Purchase Reversal", "Time-out Reversal", "Mail/Phone Reversal", "Void …") ≠ TD message "Financial Transaction Request" | Low | `8`, `Z`, `C`, `U` | TC-039821 leg 2 | 95 TCs / 111 files | 11.1 | Align labels | Generator |
| **G-02** | No expected response asserted: Merchandise Return (63 TCs) and Balance Inquiry (10) first legs; 126 positive flows' follow-on legs (reversal 28, TOR 60, cancellation 31, void 18, MOTO reversal 5) | Medium | Return, Balance Inquiry, all follow-ons | TC-041113, TC-039821 leg 2 | 182 distinct positive TCs | Response codes p.403–404 | Assert the expected response per leg | Generator / SME |
| **G-03** | Chip Fallback modelled only as `79`; swiped fallback `80` never tested | Medium | All | 235 fallback legs, 0 with `80` | – | p.162 *"Always send the Fallback Entry Mode of '80'"* | Add `80` TCs per transaction type | Test design |
| **G-04** | Keyed follow-on E12 changes format MMYY → YYMM | Medium (open question) | `8`, `Z`, `S`, `C` after `01`/`79`/`10` | `TD-TC-039943.step2.reversal.json:15` | 52 TCs / 58 files | p.372 vs p.81 | Confirm (Q-01) | SME |
| **G-05** | Generator self-verification `PASS` despite D-01 – D-11 | Medium | All | all sampled TCs | 1,993 host TCs | – | Add these checks to generator verification | Generator |

---

## 8. Traceability – Where Each Check and Finding Can Be Validated

**How to use this section:**
- Every page reference in this report is the **PDF page number** of `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf` (Software Version ATL105, Release 2026-4, October 09, 2026). The printed page label in the footer of that page is given in brackets, for example *p.417 [13-77]*.
- Test data locations are `<file>:<line>` in `C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Downloads\mastercard_credit_new\test_data\`.
- Test case details (legs, expected response, status) are in `test_cases\test_cases.jsonl`, searchable by TC ID.

### 8.1 Checks → specification source

| # | What is checked | Spec section / element / appendix | PDF page [printed] | What to read there |
|---|---|---|---|---|
| C-01 | Message Format Version `ATL105` | Element No. 55 – Message Format Version Identifier; §11.1 Financial Transactions | p.166 [11-3] | Data Section 1 layout |
| C-02 | Number of Segments = segments present | Element No. 63 – Number of Segments | p.395 [13-55] | Valid values |
| C-03 | Segment 100 field order, presence and Segment Length (fields + 17 separators) | §12.1 Standard Message Data Segment | p.223–225 [12-6 – 12-8] | *"All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator."* |
| C-04 | Information Byte `0` | Element No. 44 – Information Byte | p.386 [13-46] | Valid codes |
| C-05 | Terminal Identifier: State Code in positions 3–4 | Element No. 102 – Terminal Identifier; **Appendix D – Valid State Codes** | p.417 [13-77]; p.514–517 [App. D-1 – D-4] | *"State Code (Pos. Nos. 3–4) … ANSI® Code"*; US states p.514–516; Canada (`72` Yukon, `67`, `68`, `76`) p.517; military (`57`) p.516 |
| C-06 | Prompt Code = Transaction Type + Card Type | Element No. 78 – Prompt Code; **Appendix G – Valid Transaction Type Codes**; **Appendix E – Valid Card Type Codes** | p.400 [13-60]; p.545–546 [App. G-1 – G-2]; p.521 [App. E-4] | `0` Purchase, `3` Auth Only, `4`/`5` CAT, `6` MOTO Purchase, `7` Return, `8` Purchase Reversal, `A` Account Verification, `B` MOTO Auth Only, `C` MOTO Reversal, `E` Balance Inquiry, `S` Cancellation, `U` Void of Return, `Z` TOR; Card Type `020` Credit |
| C-07 | Credit transaction types supported | §10.1.2 Supported Transaction Types (credit) | p.83 [10-4] | List of supported credit transactions (Account Verification not listed) |
| C-08 | Account Number present | Element No. 2 – Account Number; §12.1 field 6 | p.363 [13-23]; p.224 [12-7] | Required |
| C-09 | Track 2 data / keyed expiry (MMYY) | Element No. 12 – Card Discretionary Block Data | p.371–372 [13-31 – 13-32] | Track 2 data after `=`; *"For a card whose number has been manually entered, the expiration date is in MMYY format"* |
| C-10 | Follow-on transactions use truncated Track 2 | §10.1.1.2 Track Support; Appendix J note 1 | p.81 [10-2]; p.638 [App. J-1] | *"All follow-up transactions should use truncated Track 2"*; follow-ons pass account number and expiration date only; `90` → `02` |
| C-11 | Manual entry allowed on credit | §10.1.1.3 Manual Entry | p.81 [10-2] | *"Manual entry is allowed on a credit card transaction"* |
| C-12 | Encrypted PIN Block format | Element No. 33 – Encrypted PIN Block Data | p.382 [13-42] | 16–20-byte KSN + 16-byte PIN block; invalid composition is declined |
| C-13 | Offline vs online PIN | §10.14.3 EMV PIN Processing | p.161–162 [10-82 – 10-83] | *"Offline PIN … This functionality is exclusive to EMV card transactions"*; online PIN *"electronically sent to … the card issuer"* |
| C-14 | No cashback on Mastercard credit | §10.14.1 Process Overview | p.160 [10-81] | *"First Data does not support cashback for Visa or MasterCard credit"* |
| C-15 | Amounts | Element No. 58 – Nonfuel Amount; Element No. 17 – Cash Amount | p.393 [13-53]; p.375 [13-35] | Format and length |
| C-16 | Sequence Number unique; same on follow-ons | Element No. 86 – Sequence Number | p.409 [13-69] | *"In the case of a purchase reversal/void or time-out reversal transaction, the Sequence Number must be the same as in the original"* |
| C-17 | Approval Number on reversals; absent on new requests | Element No. 5 – Approval Number | p.368 [13-28] | *"Required on reversals for matching information to the original purchase. If it is included in a Purchase Request, then the Purchase Request is considered preauthorized"* |
| C-18 | Auth Only reversal = Cancellation `S`, with Approval Number and Sequence Number | §10.1.2.2 Authorization Only Reversal Transaction | p.85 [10-6] | Matching rules; *"Prompt Code must contain a Transaction Type code 'S'"* |
| C-19 | Reversal / TOR amount | §10.1.2.1 Partial Approval Transaction | p.84 [10-5] | Reversal = approved amount; TOR = requested amount |
| C-20 | Local Date / Time only on preauthorized transactions | §12.1 field 16; Element No. 49 | p.225 [12-8]; p.388 [13-48] | *"local date and local time of the preauthorized transaction"* |
| C-21 | Partial Approval Indicator | Element No. 121 | p.440 [13-100] | *"Required on all transactions"* |
| C-22 | Segment 111 layout and Segment Length (+3 separators) | §12.10 Variable Information Data Segment | p.246 [12-29] | Separators only between Fields 1–2, before the section and after the last repetition |
| C-23 | Variable Information Indicator values | Element No. 111 / 112 / 113 | p.422–426 [13-82 – 13-86] | `003` AVS, `005` POS entry mode, `030`, `031`, `043` |
| C-24 | Table 005 POS Entry Mode | Appendix I (Table 005); **Appendix J – Valid POS Entry Mode Codes** | p.555 [App. I-6]; p.638–639 [App. J-1 – J-2] | `01`, `02`, `05`, `07`, `10`, `79`, `80`, `82`, `90`, `91`; position 3 terminal capability |
| C-25 | Table 030 POS Condition Code required for EMV and COF | Appendix I (Table 030); **Appendix Q – Valid National POS Condition Codes** | p.568 [App. I-19]; p.690–696 [App. Q-1 – Q-7] | *"Required for all EMV transactions … and all Credential on File transactions"*; `2100` = mail / telephone order (p.696); terminal types (p.692) |
| C-26 | Table 031 Terminal Capability | Appendix I (Table 031) | p.569 [App. I-20] | `12` hybrid; *"do not change regardless of the POS Entry Mode"* |
| C-27 | AVS request data | §10.1.3 Address Verification Service; Appendix I Table 003 (AVS) and Table 043 (Cardholder Postal Code) | p.86 [10-7]; p.554 [App. I-5]; p.584 [App. I-35] | AVS information is sent in Segment 111 |
| C-28 | AVS / approval response codes | Element No. 83 – Response Code | p.403–404 [13-63 – 13-64] | `0` Purchase approved, `2` Auth Only approved, `3` Auth Only with AVS, `4` Purchase with AVS |
| C-29 | Segment 130 layout and length | §12.20 EMV Request Data Segment; §11.8 EMV Financial Transaction | p.270–271 [12-53 – 12-54]; p.204 [11-41] | Field list and separators |
| C-30 | E187 – E192 | Element Nos. 187–192 | p.476–480 [13-136 – 13-140] | E188 *"Fixed length of three bytes"*; E189 length; E190 TLV rules; E191 `001`; E192 length |
| C-31 | EMV chip data content | Element No. 190 – EMV Chip Data; Appendix R | p.478 [13-138]; p.697 [App. R-1] | *"All data elements must contain the exact values that were present on the card to terminal interface"*; AID 84 / 9F06 required; tags 5A / 57 forbidden |
| C-32 | E118 EMV Additional Information | Appendix T | p.701 [App. T-1] | `EMVYES` / `EMVNOT` |
| C-33 | EMV data not required on reversals | §10.14.2.4 Supported Transaction Types (EMV) | p.161 [10-82] | *"EMV data is not required on Reversal transactions"* |
| C-34 | EMV fallback entry mode | §10.14.4 EMV Fallback Transaction Processing | p.162 [10-83] | Chip card swiped at an EMV device → *"Always send the Fallback Entry Mode of '80'"* |
| C-35 | Contactless mobile / tokenization | §10.13.2.1 NFC – In Person Purchase; §10.13.4 Processing Rules; §12.19 NFC Payment Tokenization Data Segment (Seg 123) | p.142 [10-63]; p.157 [10-78]; p.267 [12-50] | Required content for NFC / token transactions |
| C-36 | Network Token Data Request (Seg 153) | §12.38 Network Token Data Request Segment | p.310 [12-93] | Layout and separators |

### 8.2 Findings → where to validate

| ID | Validate in the test data | Validate in the spec | Step to confirm |
|---|---|---|---|
| D-01 | `TD-TC-039814.json:9` → `JX72948216050257001` (characters 3–4 = `72`) | Element 102, p.417 [13-77]; Appendix D, p.517 [App. D-4] *"Yukon YT 72"* | Open App. D: `72` is a Canadian province code, not a US state |
| D-02 | `TD-TC-039814.json:54` and any other EMV file – decode EMV Chip Data, tag `9F26` = `B4302C8AE8B7E91C` in every file | Element 190, p.478 [13-138] | Compare 9F26 / 9F36 / 9A between two TCs with different PAN and amount – they are identical |
| D-03 | `TD-TC-040035.json:14` and `TD-TC-040009.json:14` – same PAN `5134086264881704`, same amount line 19 | TC objective (`test_cases.jsonl`, TC-040035 vs TC-040009); Element 83 response codes p.403 [13-63] | Same request data cannot return both `0` (approved) and `1` (declined) |
| D-04 | `TD-TC-041290.json:23` – `ApprovalNumber` empty on a Purchase Reversal | Element 5, p.368 [13-28] *"Required on reversals"*; §10.1.2.2, p.85 [10-6] | The TC breaks two rules (no original + no Approval Number) |
| D-05 | `TD-TC-040029.json` = `TD-TC-040009.json` (no PIN, no EMV segment) | §10.14.3, p.162 [10-83] *"exclusive to EMV card transactions"*; Table 005 `011` via App. J p.638 [J-1] | Offline PIN is impossible on a keyed mail / phone transaction |
| D-06 | `TD-TC-040030.json` Segment 111 – only Tables 005 / 031 / 030 | §10.1.3, p.86 [10-7]; Table 003 p.554 [App. I-5]; Table 043 p.584 [App. I-35]; Response codes `3` / `4` p.404 [13-64] | No AVS table is sent; the TC expects `0`, not `4` |
| D-07 | `TD-TC-040111.json:16` → `"PIN"` | Element 33, p.382 [13-42] | 3 characters vs a 32–36 character KSN + PIN block |
| D-08 | `TD-TC-040126.json:16–24` (PIN `16`, Cash `1`, Approval Number, Local Date) | p.160 [10-81] (no cashback); Element 5 p.368 [13-28]; §12.1 field 16 p.225 [12-8]; Element 33 p.382 [13-42] | Each filler value conflicts with the cited rule |
| D-09 | EMV TLV `9F34 = 420300` with line 16 empty (4 TCs) | §10.14.3, p.162 [10-83]; Element 33, p.382 [13-42] | Online PIN CVM requires a PIN block |
| D-10 | `TD-TC-039888.json:15` – characters 5–7 of `311020188692558` = service code `201` | Table 031 p.569 [App. I-20]; App. J `91` p.638 [J-1]; §10.14.4 p.162 [10-83] | SME decision (Q-06) |
| D-11 | `TD-TC-040959.json` – no Segment 123 | §10.13.2.1 p.142 [10-63]; §12.19 p.267 [12-50] | SME decision (Q-07) |
| D-12 | `<AWAITING:` text in 62 files (e.g. Table 003 on `TD-TC-040118.json`) | §12.10 p.246 [12-29] | Values to be supplied by the client |
| G-01 | `test_cases.jsonl` TC-039821 leg 2 `message = "Purchase Reversal"` vs `TD-TC-039821.step2.reversal.json:2` `"Financial Transaction Request"` | §11.1 Financial Transactions, p.166 [11-3] | Label mismatch only |
| G-02 | `test_cases.jsonl` TC-041113 `tx_legs[0].expect` → tier `FLAG`, `response_code` null | Element 83, p.403–404 [13-63 – 13-64] | No asserted response for the leg |
| G-03 | All Chip Fallback TCs: Table 005 `791`; none with `80x` | §10.14.4 p.162 [10-83]; App. J p.638 [J-1] | `80` never generated |
| G-04 | `TD-TC-039943.step1.purchase.json:15` `1127` → `TD-TC-039943.step2.reversal.json:15` `2711` | Element 12 p.372 [13-32] (MMYY; *"use the same credentials"* on retries) vs §10.1.1.2 p.81 [10-2] (truncated Track 2) | Open question Q-01 |
| G-05 | `test_cases.jsonl` → `verification.status = "PASS"` on the TCs above | – | Generator check did not catch D-01 – D-11 |

### 8.3 Sampled TC → test data file → spec sections

| Transaction type | Sampled TCs | Test data files (pattern) | Primary spec sections |
|---|---|---|---|
| Purchase/Capture | TC-039814, TC-039838, TC-039862, TC-039888, TC-039959 | `TD-TC-<id>.json` | App. G `0` p.545 [G-1]; §10.1.2 p.83 [10-4]; §12.1 p.223 [12-6]; §12.20 p.270 [12-53] (EMV) |
| Authorization Only | TC-040608, TC-040722, TC-040837, TC-040959, TC-040822 | `TD-TC-<id>.json` | App. G `3` p.545 [G-1]; Element 83 `2` p.404 [13-64] |
| Merchandise Return | TC-041113, TC-041122, TC-041131, TC-041140, TC-041157 | `TD-TC-<id>.json` | App. G `7` p.546 [G-2]; §10.1.2 p.83 [10-4]; E190 9C p.478 [13-138] |
| Mail/Phone Purchase | TC-040009, TC-040043, TC-040029, TC-040030, TC-040035 | `TD-TC-<id>.json` | App. G `6` p.545 [G-1]; Table 030 `2100` p.696 [Q-7]; §10.1.3 AVS p.86 [10-7] |
| Mail/Phone Authorization Only | TC-041069, TC-041093, TC-041082, TC-041072, TC-041085 | `TD-TC-<id>.json` | App. G `B` p.546 [G-2]; §12.38 Seg 153 p.310 [12-93] |
| Balance Inquiry | TC-041180, TC-041181, TC-041182, TC-041183, TC-041186 | `TD-TC-<id>.json` | App. G `E` p.546 [G-2]; §10.1.2 p.83 [10-4]; §10.14.3 p.162 [10-83] |
| Account Verification | TC-040496 | `TD-TC-040496.json` | App. G `A` p.546 [G-2]; §10.1.2 p.83 [10-4] |
| Purchase Reversal | TC-039943, TC-039968, TC-039992, TC-039821, TC-041290 | `TD-TC-<id>.step1.purchase.json`, `.step2.reversal.json` | App. G `8` p.546 [G-2]; Element 5 p.368 [13-28]; Element 86 p.409 [13-69]; §10.1.1.2 p.81 [10-2]; §10.14.2.4 p.161 [10-82] |
| Time-out Reversal | TC-039870, TC-039896, TC-039920, TC-039944, TC-039946 | `.step2.timeout-reversal.json` | App. G `Z` p.546 [G-2]; §10.1.2.1 p.84 [10-5]; Element 86 p.409 [13-69]; App. J note 1 p.638 [J-1] |
| Cancellation | TC-040912, TC-041025, TC-040133, TC-040247, TC-041497 | `.step1.auth-only.json`, `.step2.cancellation.json` | App. G `S` p.546 [G-2]; §10.1.2.2 p.85 [10-6] |
| Void of a Merchandise Return | TC-041171, TC-041107, TC-041116, TC-041125, TC-041564 | `.step1.return.json`, `.step2.void-return.json` | App. G `U` p.546 [G-2]; Element 5 p.368 [13-28] |
| Mail/Phone Reversal | TC-040014, TC-040048, TC-040020, TC-040053, TC-040018 | `.step1.moto-purchase.json`, `.step2.moto-reversal.json` | App. G `C` p.546 [G-2]; Element 5 p.368 [13-28]; Element 86 p.409 [13-69] |

---

## 9. Defect × Transaction-type Matrix (sample + delivery scan)

| | Purchase | Auth Only | Return | MOTO Purch. | MOTO Auth | Bal. Inq. | Acct Verif. | Reversal | TOR | Cancel | Void Return | MOTO Rev. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D-01 Terminal ID | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| D-02 Static EMV | ✔ | ✔ | ✔ | | | ✔ | | (orig.) | | (orig.) | (orig.) | |
| D-03 Decline uses approved card | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | | | | | | |
| D-04 No-original without E5 | | | | | | | | ✔ | | ✔ | ✔ | ✔ |
| D-05 Offline PIN non-EMV | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | | | | | | |
| D-06 AVS | | ✔ | | ✔ | ✔ | | | | | | | |
| D-07 E33 `PIN` | | ✔ | | | | | | | | | | |
| D-08 Optional filler | | ✔ | | | | | | | | | | |
| D-09 Online PIN no E33 | ✔ | ✔ | | | | | | | | | | |
| D-10 `91` chip card | ✔ | ✔ | ✔ | | | ✔ | | ✔ | ✔ | ✔ | ✔ | |
| D-11 Mobile no token | ✔ | ✔ | ✔ | | | | | ✔ | ✔ | ✔ | ✔ | |
| G-02 No expected response | | | ✔ | | | ✔ | | ✔ | ✔ | ✔ | ✔ | ✔ |

---

## 10. What Conforms to the Specification

- **Prompt Code per transaction type:**
  - Every leg in the sample has the correct transaction type code with Card Type `020`.
  - Auth Only is reversed with `S` (p.85).
  - CAT codes `4` / `5` are used on unattended petroleum terminals.
- **Card data:**
  - 16-digit, Luhn-valid Mastercard PANs.
  - Track 2 is `YYMM` + service code; keyed expiry is MMYY (p.372).
  - Follow-ups use truncated Track 2 (p.81).
- **Segment lengths:** Seg 100, Seg 111, Seg 130 and Seg 153 recompute exactly.
- **Flow linkage:** Sequence Number, amount, PAN, Terminal ID and entry mode are carried on every positive follow-on (`8`, `Z`, `S`, `U`, `C`), with `90 → 02`. The Approval Number placeholder is used on `8` / `S` / `U` / `C` and not on TOR. No EMV data appears on reversals (p.161).
- **Transaction-type specifics:**
  - Merchandise Return EMV `9C 20`.
  - Balance Inquiry sends no amount.
  - Petroleum sends Fuel Purchase Amount with Nonfuel `0`, and 9F02 = total.
  - MOTO Table 030 presentation `2100` (App. Q p.696).
  - COF tables 030 / 032 / 049 / 056 are carried on follow-ons.
  - Network Token Seg 153 is present where named.
- **Tables:** Table 030 is present on every file (required for EMV and COF, p.568), and Table 031 `12` is constant (p.569).
- **EMV format:** E187 25 digits, E188 `001`, E189 including the BCD prefix, AID `A0000000041010`, no tags 5A / 57, E118 `EMVYES`.
- **Negative TOR without original (TC-039946):** isolates the intended rule correctly.
- **Account Verification:** correctly expected to decline for MC credit (p.83).

---

## 11. Open Questions

| # | Question | Related |
|---|---|---|
| Q-01 | For keyed originals (`01`, `79`, `10`), should follow-on E12 repeat MMYY or send truncated Track 2 YYMM? | G-04 |
| Q-02 | Which test card / amount triggers an issuer decline for the *"card issuer declines"* TCs? | D-03 |
| Q-03 | Which rule makes a Cancellation *"not allowed here"* at a petroleum attended terminal (TC-041497)? ATL105 p.85 permits credit Auth Only Reversal | D-04 |
| Q-04 | What is the expected response code for an approved Merchandise Return, Void of Return and Balance Inquiry (p.403–404 has no specific code)? | G-02 |
| Q-05 | Is Table 030 terminal type `04` (ECR) intended for all POS, petroleum (`07` fuel machine) and MOTO (`19` call center) TCs? | Baseline |
| Q-06 | Is `91` contactless magstripe with a chip (`2xx`) card a valid MasterCard scenario? | D-10 |
| Q-07 | Which message composition (Seg 123, Table 032 sub-tables) does Contactless Mobile `82` require? | D-11 |

---

## 12. Recommendations

1. **Fix D-01 in the generator.** Use a valid US ANSI state code consistent with 9F1A `0840`; then use BUYPASS-assigned TIDs.
2. **Replace the static EMV template (D-02)** with per-transaction chip data, and separate contact and contactless profiles.
3. **Rework the negatives (D-03, D-04)** so each one breaks exactly one rule:
   - decline-trigger cards or amounts for issuer declines
   - a populated Approval Number on "no original" reversal-type TCs
4. **Correct the positive TCs that cannot be approved as modelled:**
   - D-05 offline PIN: EMV only, and none on mail/phone
   - D-06 AVS: add AVS data and expect `3` / `4`
   - D-07 / D-09 PIN data
   - D-08 filler values
5. **Assert an expected response on every leg (G-02).** Add swiped-fallback `80` TCs for each transaction type (G-03).
6. **Resolve the SME items:** D-10, D-11, Q-01 – Q-07. Supply the 62 outstanding client inputs (D-12).
7. **Add the checks in this report to the generator's self-verification (G-05).**
