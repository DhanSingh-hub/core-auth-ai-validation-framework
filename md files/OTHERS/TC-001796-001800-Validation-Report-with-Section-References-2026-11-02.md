# Test Data Validation Report with ATL105 Section References: TC-001796 to TC-001800

| Item | Detail |
|---|---|
| Report date | 2026-11-02 |
| Scope | 5 test cases (TC-001796 to TC-001800) and their 7 test data files in `test_data/` |
| Requirement | `BR-12B94100` |
| Scenario | `TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE` (display `BR1_TS3`) |
| Build | `buypass-atl105-mastercard-credit-bada93f456` |
| Validation framework | `regression-artifact-validator` (ATL105 knowledge base: Segment 100/111 rule catalogs, Appendix I/J tables) |
| Rulebook | *BUYPASS® Platform ATL105 Message Format Specifications*, Release **2026-4**, October 09, 2026 (`regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf`) |
| Text copy used for verification | `regression-artifact-validator/specifications/ATL105/docs/specs/extracted_text_new.txt` |

> **How to read references.** Each reference gives the **ATL105 section number**, the **PDF page** and the **printed page label**, for example *§10.1.2.1, p.84 (10-5)*. Element rules in Chapter 13 are given as *§13.2, Element nn*.
> **Scope:** This is an offline desk review. No message was sent to the BUYPASS host, and the findings are not SME-approved.

Related reports in this folder: [short findings report](./TC-001796-001800-Test-Data-Validation-2026-11-01.md) · [detailed explanation guide](./TC-001796-001800-Detailed-Explanation-Guide-2026-11-01.md)

---

## 1. Verdict Summary

| # | Test case | Display ID | Objective | Test data file(s) | Verdict | Why (one line) |
|---|---|---|---|---|---|---|
| 1 | TC-001796 | BR1_TS3_TC1 | Purchase approved | `TD-TC-001796.json` | ✅ **VALID** | Every field matches the TC and the ATL105 rules. |
| 2 | TC-001797 | BR1_TS3_TC3 | Track 2 unreadable → Track 1 sent → approved | `TD-TC-001797.json` | ❌ **NOT VALID** | Contains Track 2 data, not Track 1 data (§10.1.1.2, §13.2 Element 2). |
| 3 | TC-001798 | BR1_TS3_TC4 | Swiped/keyed at RFID-equipped terminal → approved | `TD-TC-001798.json` | ❌ **NOT VALID** | Table 031 = `12` (chip reader) contradicts PIN capability `8` (no chip) (Appendix I Table 031, Appendix J). |
| 4 | TC-001799 | BR1_TS3_TC5 | Partial approval → remainder on 2nd card | `TD-TC-001799.step1.purchase.json`, `TD-TC-001799.step2.split-tender.json` | ⚠️ **CONDITIONALLY VALID** | Links are correct, but the step 2 Segment Length `093` is based on a dummy amount (§13.2 Element 84). |
| 5 | TC-001800 | BR1_TS3_TC6 | Partial approval → Purchase Reversal of approved amount | `TD-TC-001800.step1.purchase.json`, `TD-TC-001800.step2.reversal.json` | ⚠️ **CONDITIONALLY VALID** | The reversal amount placeholder points to the wrong field, and Segment Length `088` is stale (§10.1.2.1, §13.2 Element 84). |

**Totals:** 1 valid · 2 not valid · 2 conditionally valid · 11 defects (3 High, 5 Medium, 3 Low)

---

## 2. Traceability

### 2.1 Requirement → Scenario → Test Case → Test Data

| Requirement | Scenario | Test case | Template | Check ID | Message chain | Test data | TC status | Verdict |
|---|---|---|---|---|---|---|---|---|
| BR-12B94100 | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE (BR1_TS3) | TC-001796 (BR1_TS3_TC1) | T1-PUR | TX:T1:…:6b348609c8 | 0 | [TD-TC-001796.json](../test_data/TD-TC-001796.json) | ready | ✅ |
| BR-12B94100 | BR1_TS3 | TC-001797 (BR1_TS3_TC3) | T2-TRACK1 | TX:T2:…:ecde666207 | 0 | [TD-TC-001797.json](../test_data/TD-TC-001797.json) | ready | ❌ |
| BR-12B94100 | BR1_TS3 | TC-001798 (BR1_TS3_TC4) | T2-RFID-TERMINAL | TX:T2:…:f69ff7c372 | 0 | [TD-TC-001798.json](../test_data/TD-TC-001798.json) | ready | ❌ |
| BR-12B94100 | BR1_TS3 | TC-001799 (BR1_TS3_TC5) | T4-PUR-SPLIT | TX:T4:…:c7d6c417b6 | 0 → 0 | [step 1](../test_data/TD-TC-001799.step1.purchase.json) · [step 2](../test_data/TD-TC-001799.step2.split-tender.json) | needs_client_input | ⚠️ |
| BR-12B94100 | BR1_TS3 | TC-001800 (BR1_TS3_TC6) | T4-PUR-REVERSAL | TX:T4:…:99186ef157 | 0 → 8 | [step 1](../test_data/TD-TC-001800.step1.purchase.json) · [step 2](../test_data/TD-TC-001800.step2.reversal.json) | needs_client_input | ⚠️ |

Common dimensions: BUYPASS · ATL105 · Mastercard · Credit · Purchase/Capture · Magnetic Stripe · Merchant M01 (placeholder) · Terminal `JX72948216050257001`.

### 2.2 Test Case → ATL105 Sections Used

| Test case | ATL105 sections applied | KB / TC rule IDs |
|---|---|---|
| All | §12.1 Standard Message Data Segment (p.223-225); §12.10 Variable Information Data Segment (p.246); §13.2 Element 63 Number of Segments (p.395); §13.2 Element 78 Prompt Code (p.400-401); §13.2 Element 84 Segment Length (p.406); §13.2 Element 86 Sequence Number (p.409); Appendix C Authorizer codes (p.511); Appendix E Card Type codes (p.521); Appendix G Transaction Type codes (p.545-546); Appendix I Table 005 (p.555) and Table 031 (p.569); Appendix J Entry Mode / PIN capability codes (p.638-639) | LEG-TXN-TYPE, LEG-CARD-TYPE, LEG-ENTRY-MODE, SEG-111-REQUIRED, TABLE-031-POPULATED, BR-569-1, SEG111-R-002, SEG111-R-007 |
| TC-001796 | §10.1.1.2 Track Support (p.81); §13.2 Element 2 Account Number (p.364); §13.2 Element 83 Response Code (p.404) | — |
| TC-001797 | §10.1.1.2 Track Support (p.81); §10.1.8.2 Track Support Requirements (p.94); §13.2 Element 2 Account Number, Track 1 rule (p.365) | — |
| TC-001798 | §10.1.5 Radio Frequency Identification Service (p.86); Appendix I Table 031 (p.569); Appendix J PIN Entry Capability hierarchy (p.639) | BR-569-1 |
| TC-001799 | §10.1.2.1 Partial Approval Transaction (p.84); §10.1.6.1.3 Split Tender Processing (p.87); §2.3.1 Time-out by Customer's Host/Controller/POS System (p.40); §11.1.2 Response (p.170-171); §13.2 Element 5 Approval Number (p.368) | BR-368-2, LEG-NO-APPROVAL-ON-NEW-TRANSACTION, SPLIT-TENDER-CARD-B |
| TC-001800 | §10.1.2.1 Partial Approval Transaction (p.84); §10.1.8.2 Track Support Requirements (p.94); §11.1.2 Response (p.170-171); §13.2 Element 86 Sequence Number (p.409); §13.2 Element 121 Partial Approval Indicator (p.440); Appendix G (p.546); Appendix J footnote (p.638) | BR-409-3 |

### 2.3 Finding → Section → Defect

| Finding | File | ATL105 section · page (printed) | Defect |
|---|---|---|---|
| Track 2 sent where Track 1 required | TD-TC-001797.json | §10.1.1.2 · p.81 (10-2); §13.2 Element 2 · p.365 (13-25) | D-1797-01 |
| Duplicate card of TC-001796 | TD-TC-001797.json | — (test design) | D-1797-02 |
| Table 031 `12` with PIN capability `8` | TD-TC-001798.json | Appendix I Table 031 · p.569 (I-20); Appendix J · p.639 (J-2) | D-1798-01 |
| Keyed variant missing | TC-001798 | §10.1.5 · p.86 (10-7); Appendix J · p.638 (J-1) | D-1798-02 |
| Step 2 Segment Length on dummy amount | TD-TC-001799.step2.split-tender.json | §13.2 Element 84 · p.406 (13-66); §12.1 · p.223 (12-6) | D-1799-01 |
| Dummy remainder > requested amount | TC-001799 step 2 | §10.1.2.1 · p.84 (10-5) | D-1799-02 |
| Reversal amount placeholder references the wrong field | TD-TC-001800.step2.reversal.json | §10.1.2.1 · p.84 (10-5); §11.1.2 · p.170-171 (11-7, 11-8) | D-1800-01 |
| Step 2 Segment Length on dummy values | TD-TC-001800.step2.reversal.json | §13.2 Element 84 · p.406 (13-66) | D-1800-02 |
| Dummy reversal amount > original | TC-001800 step 2 | §10.1.2.1 · p.84 (10-5) | D-1800-03 |
| Partial Approval Indicator on reversal | TD-TC-001800.step2.reversal.json | §13.2 Element 121 · p.440 (13-100) | D-1800-04 |
| Table 005 cited on wrong page (548 instead of 555); split tender cited from the healthcare section | All 5 TCs; TC-001799 | Appendix I · p.555 (I-6); §10.1.6.1.3 · p.87 (10-8) | D-ALL-01 |

---

## 3. Common Checks Applied to Every File

| ID | Check | ATL105 reference | Rule text (verbatim) |
|---|---|---|---|
| C01 | TD value = TC value for every field | TC JSON | — |
| C02 | Number of Segments = segments sent (`02`) | §13.2 Element 63 · p.395 (13-55) | "Number: 63 Name: Number of Segments" |
| C03 | Segment 100 length = data + one Field Separator per field (17) | §12.1 · p.223 (12-6); §13.2 Element 84 · p.406 (13-66) | "All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." / "calculated using the lengths of all data elements in the segment plus all Field Separators" |
| C04 | Segment 111 length = Type + Length + section + 3 FS | §12.10 · p.246 (12-29) | "Field Separators are not between the elements in Variable Information Section… A Field Separator follows the final Variable Information Section." |
| C05 | Prompt Code pos 1 = Transaction Type, pos 2-4 = Card Type | §13.2 Element 78 · p.401 (13-61); Appendix G · p.545-546; Appendix E · p.521 (E-4) | "position no. 1 is the Transaction Type… position nos. 2–4 are the Card Type"; "0 POS Purchase/Capture"; "8 Purchase reversal"; "020 Credit Credit" |
| C06 | Entry mode valid for the leg | Appendix I Table 005 · p.555 (I-6); Appendix J · p.638 (J-1) | "01 Manual/keyed"; "02 Magnetic stripe read with partial track data"; "90 Magnetic stripe read with full track data" |
| C07 | Table 031 present with a valid code | Appendix I Table 031 · p.569 (I-20) | "Terminal Capability values must be populated for all transactions" |
| C08 | PAN is Mastercard, 16 digits, Luhn-valid; expiry not passed | §13.2 Element 2 · p.364; Appendix C · p.511 | "03 MasterCard – Credit" |

Automated results:

| File | Seg 100 declared / computed | Seg 111 declared / computed | Luhn | Expiry (YYMM) |
|---|---|---|---|---|
| TD-TC-001796.json | 089 / 89 ✅ | 026 / 26 ✅ | ✅ | 3005 ✅ |
| TD-TC-001797.json | 089 / 89 ✅ | 026 / 26 ✅ | ✅ | 3005 ✅ |
| TD-TC-001798.json | 089 / 89 ✅ | 026 / 26 ✅ | ✅ | 3003 ✅ |
| TD-TC-001799.step1.purchase.json | 089 / 89 ✅ | 026 / 26 ✅ | ✅ | 2906 ✅ |
| TD-TC-001799.step2.split-tender.json | 093 / runtime ⚠️ | 026 / 26 ✅ | ✅ | 3103 ✅ |
| TD-TC-001800.step1.purchase.json | 089 / 89 ✅ | 026 / 26 ✅ | ✅ | 2708 ✅ |
| TD-TC-001800.step2.reversal.json | 088 / runtime ⚠️ | 026 / 26 ✅ | ✅ | 2708 ✅ |

---

## 4. Findings per Test Case

### 4.1 TC-001796 · Purchase approved · ✅ VALID

**Traceability:** BR-12B94100 → BR1_TS3 → TC-001796 (T1-PUR) → `TD-TC-001796.json`

| Field | TC value | TD value | ATL105 reference | Result |
|---|---|---|---|---|
| Message Format Version / Number of Segments | ATL105 / derived | ATL105 / 02 | §13.2 Element 55 p.391; Element 63 p.395 | ✅ |
| Segment Type / Segment Length | 100 / derived | 100 / 089 | §12.1 p.223; §13.2 Element 84 p.406 | ✅ (89 computed) |
| Information Byte | 0 | 0 | §12.1 p.223 | ✅ |
| Terminal Identifier | JX72948216050257001 | same | §12.1 p.223 | ✅ |
| Prompt Code | 0020 | 0 + 020 | §13.2 Element 78 p.400-401; App. G p.545; App. E p.521 | ✅ Purchase, Credit |
| Account Number | 5159417392576181 | same | §13.2 Element 2 p.364 | ✅ MC, Luhn OK |
| Card Discretionary Block Data | 300510138259706 | same | §13.2 Element 12; §10.1.1.2 p.81 | ✅ Track 2 (exp 3005, svc 101) |
| Nonfuel Amount | 1500 | 1500 | §12.1 p.224 | ✅ |
| Sequence Number | 017961 | 017961 | §13.2 Element 86 p.409 | ✅ |
| Partial Approval Indicator | 1 | 1 | §13.2 Element 121 p.440 | ✅ |
| Conditional fields (PIN, pump, fuel, tax, cash, approval no., local date/time) | omitted | empty | §12.1 p.223-225 | ✅ |
| Table 005 | 901 | 901 | App. I p.555; App. J p.638-639 | ✅ swipe, PIN cap 1 |
| Table 031 | 12 | 12 | App. I p.569 | ✅ |

**Why valid:** The test data reproduces the TC field for field. Both segment lengths count correctly. Every code is on the ATL105 allowed list. Track 2 is the documented default (§10.1.1.2). Expected response is `0` (§13.2 Element 83, p.404), or `F` if partially approved (§10.1.2.1, p.84).
**Observations (non-blocking):** merchant M01 is a placeholder; Information Byte and Partial Approval Indicator are provisional sample values.

---

### 4.2 TC-001797 · Track 2 unreadable → Track 1 sent · ❌ NOT VALID

**Traceability:** BR-12B94100 → BR1_TS3 → TC-001797 (T2-TRACK1) → `TD-TC-001797.json`

| Field | Test requires | TD value | ATL105 reference | Result |
|---|---|---|---|---|
| Account Number + Card Discretionary Block Data | **Unaltered Track 1**: split at first `^`, ≤ 76 bytes | `5159417392576181` + `300510138259706` (Track 2 format) | §10.1.1.2 p.81 (10-2): *"If the device cannot read Track 2, then the device should send unaltered Track 1 before attempting manual entry."*; §10.1.8.2 p.94 (10-15) (same rule); §13.2 Element 2 p.365 (13-25): *"Account Number is considered the data before the first ^ character… combined do not exceed 76 bytes for Track 1"* | ❌ |
| Distinct from base case | Different card / track data | Identical to TC-001796 except Sequence Number 017971 | — | ❌ |
| Lengths, Prompt Code, Table 005/031, Luhn | — | 089 / 026 / 0020 / 901 / 12 | C02-C08 | ✅ |

**Why not valid:**
- The TC objective (and its `tx_legs[0].execution` step) is to send Track 1 when Track 2 cannot be read, but the data contains Track 2. The Track 1 path required by §10.1.1.2 is never exercised, so the test would only repeat TC-001796.
- The TC's own request block has the same error: it is tagged `CARD_DATA_TRACK2`, contradicting its execution instruction. The defect is therefore in both the TC and the TD.

**Fix:** Use genuine Track 1 data, e.g. `B5159417392576181^CARDHOLDER/TEST^3005101…` (≤ 76 bytes), on a different test card.

---

### 4.3 TC-001798 · Swiped/keyed at RFID-equipped terminal · ❌ NOT VALID

**Traceability:** BR-12B94100 → BR1_TS3 → TC-001798 (T2-RFID-TERMINAL) → `TD-TC-001798.json`

| Field | Test requires | TD value | ATL105 reference | Result |
|---|---|---|---|---|
| Table 005 pos 1-2 (entry mode) | 90 (swiped) | 90 | §10.1.5 p.86 (10-7): *"Even if the transaction is swiped, manually keyed… Point-of-Sale Entry Mode must be populated correctly… when an RFID receiver is present."* | ✅ |
| Table 005 pos 3 (PIN capability) | 8 (contactless MSR, no chip) | 8 | Appendix J p.639 (J-2): *"If a Contactless MSR is attached… and it has no chip capability… code 8"* | ✅ |
| **Table 031 (terminal capability)** | Must match "no chip reader" → **07** | **12** | Appendix I Table 031 p.569 (I-20): *"07 = Contactless magnetic stripe read capability (no contact or contactless chip capability)"*, *"12 = Hybrid Integrated Circuit Card Reader (Contact Chip & Contactless Chip)"*; Appendix J p.639: *"For EMV Contact and Contactless the valid PIN Entry Capability Mode code is 1 and not 8. The PIN Entry Capability Mode code 8 is reserved only for Contactless MSR"* | ❌ |
| Keyed variant | Objective says "swiped/keyed" | Only swiped (90) | §10.1.5 p.86; Appendix J p.638: *"01 Manual/keyed"* | ❌ (coverage gap) |
| PAN, expiry, lengths, Prompt Code | — | 5145819457316220 / 3003 / 089 / 026 / 0020 | C02-C08 | ✅ |

**Why not valid:**
- The message describes the same terminal twice, inconsistently. Table 005 says "contactless MSR without chip" (`8`), while Table 031 says "contact + contactless chip reader" (`12`). Appendix J reserves code 8 for terminals **without** chip capability, so `8` together with `12` breaks the ATL105 coding rules.
- Appendix I Table 031 also says certified capability "do[es] not change regardless of the POS Entry Mode". The fix therefore needs a **separate non-chip terminal profile**, not just a value change on M01's chip terminal.

**Fix:** Table 031 = `07` on a dedicated contactless-MSR terminal profile. Add a keyed leg (Table 005 = `018`), or narrow the objective to "swiped".

---

### 4.4 TC-001799 · Partial approval → remainder on 2nd card · ⚠️ CONDITIONALLY VALID

**Traceability:** BR-12B94100 → BR1_TS3 → TC-001799 (T4-PUR-SPLIT) → step 1 `TD-TC-001799.step1.purchase.json` → step 2 `TD-TC-001799.step2.split-tender.json`

| Step | Field / link | Test requires | TD value | ATL105 reference | Result |
|---|---|---|---|---|---|
| 1 | All fields vs TC | match | PAN 5125542419315585, CDBD 290610179833114, 1500, seq 017991, PAI 1, 901, 12, len 089/026 | C01-C08 | ✅ |
| 1 | Partial Approval Indicator | 1 | 1 | §10.1.2.1 p.84: *"returned when a Partial Approval Indicator value of 1 is sent"* | ✅ |
| 2 | Different card (card B) | ≠ step 1 PAN | 5183878570997608 | §10.1.2.1 p.84; §10.1.6.1.3 p.87 | ✅ |
| 2 | Same terminal | = step 1 | JX72948216050257001 | §2.3.1 p.40 (2-5) | ✅ |
| 2 | New Sequence Number | ≠ step 1 | 017992 | §2.3.1 p.40: *"Each time any financial transaction request is forwarded to BUYPASS, the financial transaction should be assigned a new Sequence Number"* | ✅ |
| 2 | No Approval Number | absent | empty | §13.2 Element 5 p.368 (an Approval Number would make it a preauthorized purchase) | ✅ |
| 2 | Amount | requested − Approved Amount | `<RemainingBalance = step 1 Nonfuel Amount - step 1 response Approved Amount>` | §10.1.2.1 p.84: *"the POS device must prompt for payment of the remaining balance due on the sale"* | ✅ (runtime) |
| 2 | **Segment Length** | computed from final content | **093** (only correct for the 8-digit dummy `55105548`) | §13.2 Element 84 p.406; §12.1 p.223 | ❌ (correct value is 086-089 at runtime) |
| 2 | TC dummy amount | < 1500 | `55105548` ($551,055.48) | §10.1.2.1 p.84 | ❌ (TC defect) |

**Why conditionally valid:** The flow logic and every link rule hold. However, the step 2 Segment Length was computed from an impossible placeholder amount. Unless the harness recalculates it after inserting the real remainder, the message length will be wrong. The test also depends on a client partial-approval test card (status `needs_client_input`).

---

### 4.5 TC-001800 · Partial approval → Purchase Reversal · ⚠️ CONDITIONALLY VALID

**Traceability:** BR-12B94100 → BR1_TS3 → TC-001800 (T4-PUR-REVERSAL) → step 1 `TD-TC-001800.step1.purchase.json` → step 2 `TD-TC-001800.step2.reversal.json`

| Step | Field / link | Test requires | TD value | ATL105 reference | Result |
|---|---|---|---|---|---|
| 1 | All fields vs TC | match | PAN 5199141082730948, CDBD 270810147316629, 1500, seq 018001, PAI 1, Approval No. empty, 901, 12, len 089/026 | C01-C08 | ✅ |
| 2 | Transaction Type | 8 (Purchase reversal) | 8020 | Appendix G p.546 (G-2): *"8 Purchase reversal"* | ✅ |
| 2 | Sequence Number | = original | 018001 | §10.1.2.1 p.84: *"The Sequence Number must be the Sequence Number contained in the original transaction request."*; §13.2 Element 86 p.409 | ✅ |
| 2 | Same card / terminal | = step 1 | same | §2.3.1 p.40 | ✅ |
| 2 | Card data on follow-on | PAN + YYMM only | `2708` | §10.1.8.2 p.94 (10-15): *"Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM)"* | ✅ |
| 2 | Entry mode | 02 (follow-on of a 90 purchase) | 021 | Appendix J p.638 footnote 1: *"They will use a PAN Entry Mode code 02 when referencing an original… transaction in which a PAN Entry Mode code 90 was used."* | ✅ |
| 2 | Approval Number | from step 1 response | `<ApprovalNumber from step 1 response>` | §11.1.2 p.170 | ✅ (runtime) |
| 2 | **Reversal amount** | **Approved Amount (Element 6)** from step 1 response | `<NonfuelAmount from step 1 response>` | §10.1.2.1 p.84: *"The amount in a Reversal (Void) request must be the amount approved in the original transaction response… BUYPASS supports reversal of a partially approved original authorization and NOT a partial reversal"*; §11.1.2 p.170-171 (response contains *Approved Amount*, no Nonfuel Amount) | ❌ |
| 2 | **Segment Length** | computed from final content | **088** (based on dummy `63096215` + `OFAKPT`) | §13.2 Element 84 p.406 | ❌ (correct value is 081-084 at runtime) |
| 2 | TC dummy amount | < 1500 | `63096215` | §10.1.2.1 p.84 | ❌ (TC defect) |
| 2 | Partial Approval Indicator on reversal | not stated | 1 | §13.2 Element 121 p.440 (describes terminal capability for partial authorization only) | ⚠️ SME review |

**Why conditionally valid:** The reversal structure is correct: type 8, same sequence number, follow-on card data, entry mode 02. Two items block execution:
1. The amount placeholder names a field ("Nonfuel Amount") that does not exist in the response. §10.1.2.1 requires the Approved Amount; using the wrong source risks a full $15.00 reversal of a partial approval.
2. The Segment Length is tied to dummy values and must be recalculated.

---

## 5. Field-Level Findings Table

| Test case and field | Value in test data | What ATL105 says (section · page) | Why it's wrong | What it should be |
|---|---|---|---|---|
| TC-001797 · Element 2 + Element 12 | `5159417392576181` + `300510138259706` | §10.1.1.2 · p.81: send unaltered Track 1 if Track 2 unreadable; §13.2 Element 2 · p.365: split at first `^`, ≤ 76 bytes | Track 2 data in a Track 1 test | Unaltered Track 1 data |
| TC-001798 · Table 031 | `12` | Appendix I Table 031 · p.569: `07` = contactless MSR, no chip; Appendix J · p.639: code 8 only for no-chip | Contradicts PIN capability `8` and "no chip reader" | `07` on a non-chip terminal profile |
| TC-001798 · Table 005 keyed variant | only `908` | §10.1.5 · p.86; Appendix J · p.638 (`01` keyed) | Keyed path in objective not covered | Add `018` variant |
| TC-001799 step 2 · Element 84 | `093` | §13.2 Element 84 · p.406 | Computed from dummy 8-digit amount | Runtime 086-089 |
| TC-001799 step 2 · Element 58 dummy | `55105548` (TC) | §10.1.2.1 · p.84 | Remainder cannot exceed 1500 | Dummy < 1500 |
| TC-001800 step 2 · Element 58 placeholder | `<NonfuelAmount from step 1 response>` | §10.1.2.1 · p.84; §11.1.2 · p.170-171 | Response has no Nonfuel Amount; rule requires Approved Amount | `<Approved Amount (Element 6) from step 1 response>` |
| TC-001800 step 2 · Element 84 | `088` | §13.2 Element 84 · p.406 | Computed from dummy values | Runtime 081-084 |
| TC-001800 step 2 · Element 58 dummy | `63096215` (TC) | §10.1.2.1 · p.84 | Larger than original 1500 | Dummy < 1500 |
| TC-001800 step 2 · Element 121 | `1` | §13.2 Element 121 · p.440 | Use on reversal not grounded | SME decision |
| All TCs · Table 005 `source_page` | 548 | Appendix I · p.555 (I-6) is Table 005; p.548 is Appendix H-2 | Wrong page reference | 555 |
| TC-001799 · split-tender basis | p.87 | p.87 is §10.1.6.1.3 *Split Tender Processing* under §10.1.6 *Healthcare Auto-Substantiation Service* | The general credit rule is §10.1.2.1 (p.84); citing the healthcare section is misleading | Cite §10.1.2.1 p.84 as the primary basis |

---

## 6. Defect Register

| ID | TC | Severity | Owner | Description | ATL105 reference | Fix |
|---|---|---|---|---|---|---|
| D-1797-01 | TC-001797 | High | TC + TD | Track 2 data where Track 1 is required | §10.1.1.2 p.81; §13.2 El.2 p.365 | Generate Track 1 data |
| D-1797-02 | TC-001797 | Low | TD | Same card as TC-001796 | — | Different test card |
| D-1798-01 | TC-001798 | High | TC + TD + client | Table 031 `12` contradicts PIN cap `8` | App. I T031 p.569; App. J p.639 | `07` + non-chip terminal profile |
| D-1798-02 | TC-001798 | Low | TC | Keyed variant missing | §10.1.5 p.86; App. J p.638 | Add `018` leg |
| D-1799-01 | TC-001799 | Medium | TD / harness | Stale Segment Length `093` | §13.2 El.84 p.406 | Recalculate at runtime |
| D-1799-02 | TC-001799 | Medium | TC | Impossible dummy remainder | §10.1.2.1 p.84 | Dummy < 1500 |
| D-1800-01 | TC-001800 | High | TD | Reversal amount from wrong field | §10.1.2.1 p.84; §11.1.2 p.170 | Use Approved Amount (El.6) |
| D-1800-02 | TC-001800 | Medium | TD / harness | Stale Segment Length `088` | §13.2 El.84 p.406 | Recalculate at runtime |
| D-1800-03 | TC-001800 | Medium | TC | Impossible dummy reversal amount | §10.1.2.1 p.84 | Dummy < 1500 |
| D-1800-04 | TC-001800 | Low | SME | PAI on reversal not grounded | §13.2 El.121 p.440 | SME decision |
| D-ALL-01 | All | Medium | TC generator | Wrong page refs (Table 005 → p.555; split tender → §10.1.2.1) | App. I p.555; §10.1.2.1 p.84 | Correct references |

---

## 7. ATL105 Section Reference Index (for manual verification)

| Section | Title | PDF page (printed) | Used for |
|---|---|---|---|
| §2.3.1 | Time-out by Customer's Host/Controller/POS System | p.40 (2-5) | New Sequence Number per request; same device |
| §10.1.1.2 | Track Support | p.81 (10-2) | Track 2 default / Track 1 fallback |
| §10.1.2.1 | Partial Approval Transaction | p.84 (10-5) | Code F, Approved Amount, remaining balance, reversal amount, reversal sequence number |
| §10.1.5 | Radio Frequency Identification Service | p.86 (10-7) | Entry mode with RFID receiver present |
| §10.1.6.1.3 | Split Tender Processing (within Healthcare Auto-Substantiation) | p.87 (10-8) | Split tender (cited by TC) |
| §10.1.8.2 | Track Support Requirements | p.94 (10-15) | Follow-on card data = PAN + YYMM |
| §11.1.2 | Response | p.170-171 (11-7, 11-8) | Approved Amount in response |
| §12.1 | Standard Message Data Segment (Seg 100) | p.223-225 (12-6 to 12-8) | Field layout, Field Separators |
| §12.10 | Variable Information Data Segment (Seg 111) | p.246 (12-29) | Separator placement, length |
| §13.2 Element 2 | Account Number | p.364-365 (13-24, 13-25) | Track 1 / Track 2 split |
| §13.2 Element 5 | Approval Number | p.368 | No approval no. on new purchase |
| §13.2 Element 55 | Message Format Version Identifier | p.391 | `ATL105` |
| §13.2 Element 63 | Number of Segments | p.395 (13-55) | `02` |
| §13.2 Element 78 | Prompt Code | p.400-401 (13-60, 13-61) | Transaction type + card type |
| §13.2 Element 83 | Response Code | p.404 (13-64) | `0` approved |
| §13.2 Element 84 | Segment Length | p.406 (13-66) | Length calculation |
| §13.2 Element 86 | Sequence Number | p.409 (13-69) | Persistence on follow-ons |
| §13.2 Element 121 | Partial Approval Indicator | p.440 (13-100) | PAI meaning |
| Appendix C | Authorizer codes | p.511 (C-1) | Mastercard = Credit |
| Appendix E | Valid Card Type Codes | p.521 (E-4) | `020` Credit |
| Appendix G | Valid Transaction Type Codes | p.545-546 (G-1, G-2) | `0` purchase, `8` reversal |
| Appendix I · Table 005 | Point-of-Service Entry Mode Information | p.555 (I-6) | 3-digit entry mode table |
| Appendix I · Table 031 | Point-of-Service Terminal Capability Codes | p.569 (I-20) | `07` vs `12` |
| Appendix J | Valid POS Entry Mode / PIN Entry Capability Codes | p.638-639 (J-1, J-2) | `90`/`02`/`01`; `1`/`8` hierarchy |

---

## 8. Open Inputs and Limitations

- **Client inputs still needed:**
  - Merchant list (M01 is a placeholder).
  - A partial-approval test card A and a second card B (TC-001799, TC-001800).
  - A Track 1-only readable card (TC-001797).
  - A non-chip contactless-MSR terminal profile (TC-001798).
- No paired response templates exist for the split-tender and reversal flows (`NO_RESPONSE_TEMPLATE`).
- This is an offline review against the 2026-4 rulebook text. Host acceptance and SME approval are still required.
