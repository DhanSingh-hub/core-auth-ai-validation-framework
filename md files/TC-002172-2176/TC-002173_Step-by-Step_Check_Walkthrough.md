# TC-002173 – Step-by-Step Test Data Check (Walkthrough for Non-Payments Readers)

This walkthrough applies the 10-step checklist to **one test case, TC-002173**. For each step it shows **what to open, what to look at, what we found, and the result**. The formal defect list for the AI team is in [TC-002173_ATL105_Field_Validation.md](./TC-002173_ATL105_Field_Validation.md). The IDs used here (FL-01 … FL-04, R-xx) are the same as in that report.

| Item | Value |
|---|---|
| Specification | BUYPASS Platform ATL105 Message Format Specifications, **Release 2026-4** (October 09, 2026). Page numbers = **PDF page numbers** |
| Test case | `test_cases\test_cases.jsonl` → line with `"id": "TC-002173"` (delivery `Downloads\31-10\mastercard_fleet`) |
| Test data | `test_data\TD-TC-002173.step1.purchase.json`, `test_data\TD-TC-002173.step2.reversal.json` |
| **Final result** | **FAIL** – 3 data defects (FL-02 to FL-04) + 1 traceability defect (O31-01); Segment 101 length (former FL-01) is a review item R-07 |

---

## Step 0 – Get ready

| Do this | Result |
|---|---|
| Open the ATL105 PDF; check the cover says **2026-4** | ✅ 2026-4 used |
| Open the two TD files and the TC line side by side in VS Code | ✅ |

---

## Step 1 – Understand what the test case wants to prove

**TC name:** *"BUYPASS ATL105 MasterCard Fleet MERCHANT 01 (POS PLACEHOLDER) Purchase/Capture – EMV Contact Chip Purchase → Purchase Reversal"*

**In plain words:** *"A company fuel/fleet MasterCard is **inserted (chip)** for a $15.00 purchase. Then the same purchase is **cancelled (reversed)**."*

The data must therefore show:

| # | Must show | Field to look at | What the data has | OK? |
|---|---|---|---|---|
| 1 | It's a **MasterCard Fleet** card | Prompt Code, last 3 digits | `080` = MasterCard fleet (Appendix E, p.522) | ✅ |
| 2 | Step 1 is a **purchase**, step 2 is a **reversal** | Prompt Code, 1st digit | `0` = Purchase, `8` = Purchase reversal (Appendix G, p.545–546) | ✅ |
| 3 | Card was read by **chip (contact)** | Table 005 (Segment 111) | `051`: `05` = chip contact, `1` = PIN capable (Appendix J, p.638–639) | ✅ |
| 4 | Step 1 carries **chip data** | Segment 130 "EMV Request Data Segment" | Present in step 1 | ✅ |
| 5 | Fleet info is sent | Segment 101 "Fleet Data Segment" | Odometer `0128345`, Vehicle `0042` | ✅ |

**Step 1 result: ✅ PASS.** The data matches the purpose of the test.

---

## Step 2 – Is it the right file?

| Check | Found | OK? |
|---|---|---|
| File names carry the TC ID | `TD-TC-002173.step1.purchase.json`, `TD-TC-002173.step2.reversal.json` | ✅ |
| One file per step (2 steps) | 2 files | ✅ |
| TD values = TC values (card, amount, sequence no., etc.) | All match | ✅ |
| Can the traceability report find these files? | ❌ `reports\traceability_matrix_full.json` points to a folder `qe_shaped_test_data\` that is **not in the delivery**, but says `file_exists: true`. The step 2 file is not traced at all. | ❌ **O31-01** |

**Step 2 result: ❌ FAIL (O31-01)** – a traceability problem, not a message-data problem.

---

## Step 3 – Check each field (length, type, value, filled/empty)

### 3a. Segment 100 – "Standard Message Data" (the main part)

| Field | Step 1 | Step 2 | ATL105 rule (page) | OK? |
|---|---|---|---|---|
| Message Format | `ATL105` | `ATL105` | Fixed "ATL105" (E55, p.391) | ✅ |
| Number of Segments | `05` | `04` | = segments present: step 1 = 100, 101, 102, 111, 130; step 2 = no 130 (E63, p.395) | ✅ |
| Information Byte | `0` | `0` | 0 = single message (E44, p.386) | ✅ |
| Terminal ID | `JX72948216050257001` | same | Max 22 (E102, p.417). ⚠️ It's a **placeholder**; digits 3–4 `72` = Yukon, Canada (App. D, p.517) | ⚠️ R-02 |
| Account Number | `5560921480341757` | same | ≤ 24 digits, MasterCard starts 51–55 (E2, p.364). Check digit (Luhn) ✅. ⚠️ Synthetic card | ⚠️ R-04 |
| Card Discretionary Data | `29112010399689665712` | `2911` | Step 1 = Track 2 data after `=`. `2911` = **expiry Nov 2029** (not expired); `201` = service code starting with **2 = chip card** ✅. Step 2 (reversal) = expiry only (10.1.8.2, p.94) | ✅ |
| Nonfuel Amount | `1500` | `1500` | ≤ 7 digits for MasterCard (E58, p.393); `1500` = $15.00 | ✅ |
| Sequence Number | `021731` | `021731` | 6 digits; a reversal carries the **same** number as the original (E86, p.409) | ✅ |
| Approval Number | empty | `<ApprovalNumber from step 1 response>` | Empty on a purchase; on a reversal it must be the 6-char value from the step 1 response (E5, p.368) | ⚠️ placeholder, filled at run time (R-10) |
| Partial Approval Indicator | `1` | `1` | 1 = supported (E121, p.440) | ✅ (R-11: SME to confirm on reversal) |
| PIN, pump, fuel, tax, cash, date/time | empty | empty | Optional; separator still sent (12.1, p.223–225) | ✅ |

### 3b. Segment 130 – "EMV Request Data" (chip data, step 1 only)

| Field | Value | ATL105 rule (page) | OK? |
|---|---|---|---|
| CA Public Key File Checksum | `2012091700000100000102171` (25 chars) | Max 25 (E187, p.476) | ✅ (sample value, R-15) |
| **EMV Card Sequence Number** | **`01` (2 chars)** | E188, p.477: *"Fixed length of three bytes, right-aligned and padded with zeroes"*, values `000`–`099` | ❌ **FL-03** → must be `001` |
| EMV Chip Data Length | `147` | = number of bytes of chip data: 294 hex characters ÷ 2 = **147** (E189, p.477) | ✅ |
| EMV Chip Data | 294 hex chars | Contains the chip "tags" (E190, App. R) | ✅ see Step 6 |
| EMV Additional Info Indicator | `001` | `001` = EMV Table Data (E191, p.479) | ✅ |
| EMV Additional Info Length | `984` | Range 001–985 (E192, p.480) | ✅ in range (but see next line) |
| **EMV Additional Information** | **984 random letters/digits** (`2M6XFE1UTKNT…`) | For indicator `001`, Appendix T-1 (p.701) allows only **`EMVYES`** or **`EMVNOT`** (length 6) | ❌ **FL-04** |

**How to check FL-03 yourself:** open step 1 JSON → line 78 → `"EMVCardSequenceNumber": "01"` → select `01` → VS Code shows **2 selected**. ATL105 says the field is fixed at 3, so it must be `001`.

**How to check FL-04 yourself:** open step 1 JSON → line 83 → it is a long block of random text. In the PDF, go to p.701 (Appendix T-1): it lists only `EMVYES` / `EMVNOT`.

**Step 3 result: ❌ FAIL** (FL-03, FL-04), with ⚠️ review items R-02, R-04, R-10, R-11.

---

## Step 4 – Check the "code" fields and that they agree with each other

| Code | Value | Meaning (page) | Agrees with the test? |
|---|---|---|---|
| Prompt Code step 1 | `0080` | `0` Purchase + `080` MasterCard fleet (App. G p.545; App. E p.522) | ✅ |
| Prompt Code step 2 | `8080` | `8` Purchase reversal + `080` MasterCard fleet (App. G p.546) | ✅ |
| Table 005 | `051` | `05` chip contact, `1` PIN capable (App. J p.638–639) | ✅ chip test |
| Table 031 | `12` | Hybrid reader: contact + contactless chip (App. I p.569) | ✅ chip-capable, matches `1` in Table 005 |
| Service code in card data | `201` | `2` = chip card | ✅ matches chip test |
| Product Code (Seg 102) | `400` | Non-fuel product | ✅ matches "Nonfuel Amount" |
| Service Level (Seg 102) | `F` | Full serve (E87, p.410) – valid, but `O` "Other/Fuel not present" may fit better | ⚠️ R-06 |

**Step 4 result: ✅ PASS** – no codes contradict each other (one ⚠️ SME question).

---

## Step 5 – Check the Segment Lengths (count the characters)

**Rule (12.1, p.223 / E84, p.406):** length = all characters in the segment **+ 1 for each separator (▲)**.

### Segment 100 – step 1 (declared `094`)

| Fields | Characters |
|---|---|
| `100` + `094` + `0` + Terminal ID (19) + `0080` | 3 + 3 + 1 + 19 + 4 = 30 |
| Account (16) + Card data (20) | 36 |
| Nonfuel `1500` + Sequence `021731` + Partial `1` | 4 + 6 + 1 = 11 |
| Empty fields | 0 |
| **Data total** | **77** |
| + 17 separators | **94** ✅ |

### Segment 100 – step 2 (declared `084`)
Card data is only `2911` (4 instead of 20 → −16), Approval Number = 6 characters once filled in → 77 − 16 + 6 = 67 + 17 = **84** ✅ (valid **after** the real Approval Number replaces the placeholder text).

### Segment 101 – Fleet (declared `035`) ⚠️ R-07 (former FL-01 – spec ambiguous)

```
101 ▲ 021 ▲ 0128345 ▲ 0042 ▲
 3 +1+ 3 +1+   7   +1+  4 +1  = 21
```
- Only Odometer and Vehicle Number are filled; fields 5–18 are empty and all come at the end.
- `035` = 21 + 14 separators (one for every empty slot, following the p.226 note *"When a field is not populated, still send the Field Separator"*).
- The spec does not settle which is right: p.223 (trailing fields *"should not be transmitted"*) gives `021`; p.227 (Fleet Tags only in Auth Completion) gives `030`; p.226 gives `035`. There is no Fleet example in the spec, and the project KB marks it **SME TBA** → **REVIEW, not a defect.**

### Segment 102 – Product Code (declared `033`) ❌ FL-02

```
102 ▲ 029 ▲ F 01 400 U 01 \ 21500 \ 1500 ▲
   8      +1 +2 + 3 +1+ 2+1+  5  +1+  4 +1 = 29
```
- 12.3, p.229: a separator follows only Segment Type, Segment Length and the last Product Amount. A `\` delimiter follows Quantity and Unit Price.
- `033` counted 4 extra separators → **wrong; should be `029`.**

### Segment 111 – Variable Information (declared `026`)
`111▲026▲` (8) + `005` `003` `051` (9) + `031` `002` `12` (8) + ▲ (1) = **26** ✅

### Segment 130 – EMV (declared `1181`)
3 + 4 + 25 + 2 + 3 + **147** (chip data counted in bytes) + 3 + 3 + 984 = 1174, + **7 separators** (6 between fields + 1 after the last section, 12.20 p.270) = **1181** ✅ for the data as it is now.
➡ After fixing FL-03 (+1) and FL-04 (984 → 6, length `006`), it becomes **`0204`**.

**Step 5 result: ❌ FAIL** (FL-02), ⚠️ REVIEW for Segment 101 (R-07). Segment 130 must be recalculated after FL-03/FL-04 are fixed.

---

## Step 6 – Check card and chip details

| Check | Found | OK? |
|---|---|---|
| Brand | `55…` = MasterCard range | ✅ |
| Check digit (Luhn) | Valid | ✅ |
| Expiry | `2911` = Nov 2029 → not expired | ✅ |
| Chip: amount (tag 9F02) | `000000001500` = $15.00 = Nonfuel Amount | ✅ |
| Chip: currency / country (5F2A / 9F1A) | `0840` = US Dollar / USA | ✅ |
| Chip: card application (84 / 9F06) | `A0000000041010` = MasterCard credit/debit | ✅ |
| Chip: transaction type (9C) | `00` = purchase | ✅ |
| Chip: card sequence (5F34) | `01` → matches E188 value (but E188 must be padded to `001`) | ✅ / FL-03 |
| Chip: cryptogram, counters, TVR | Dummy values; TVR says "online PIN entered" though no PIN is sent | ⚠️ R-16 (card simulator will give real values) |

**Step 6 result: ✅ PASS** with ⚠️ R-04 (synthetic card) and R-16 (dummy chip values).

---

## Step 7 – Check the two steps belong together (purchase → reversal)

| Check | Step 1 | Step 2 | Rule (page) | OK? |
|---|---|---|---|---|
| Same card | `5560921480341757` | same | Must match original (10.1.2.1, p.84) | ✅ |
| Same terminal | `JX72948216050257001` | same | (2.3.1, p.40) | ✅ |
| Same sequence number | `021731` | `021731` | Reversal carries the original's number (E86, p.409) | ✅ |
| Same amount | `1500` | `1500` | Full reversal of the purchase | ✅ |
| Expiry matches | `2911…` | `2911` | (10.1.8.2, p.94) | ✅ |
| Approval Number from step 1 | – | placeholder | Filled at run time (E5, p.368) | ⚠️ BLOCKED until run time (R-10) |
| No chip segment on reversal | 130 present | 130 absent | Correct for reversals (p.161) | ✅ |

**Step 7 result: ✅ PASS** (Approval Number is filled at run time).

---

## Step 8 – Check the page references in the TC

| TC cites | What we found | Result |
|---|---|---|
| Table 005 on **p.548** | In 2026-4, Table 005 is on **p.555** (App. I) and its codes on **p.638–639** (App. J). p.548 was its page in the old 2026-3 edition. | ⚠️ R-01 |
| Approval Number rule on **p.85** | p.85 is "Authorization Only Reversal" (type `S`). This test is a **Purchase** Reversal (type `8`); the right rule is **E5, p.368** | ⚠️ R-09 |

**Step 8 result: ⚠️ REVIEW** – citations need updating; the data itself is fine.

---

## Step 9 – Verdict

| Step | Result |
|---|---|
| 1 – Test purpose | ✅ PASS |
| 2 – Right files / traceability | ❌ FAIL (O31-01) |
| 3 – Field rules | ❌ FAIL (FL-03, FL-04) |
| 4 – Codes agree | ✅ PASS |
| 5 – Segment lengths | ❌ FAIL (FL-02); ⚠️ R-07 (Segment 101) |
| 6 – Card / chip | ✅ PASS (⚠️ dummy values) |
| 7 – Step-to-step | ✅ PASS (Approval Number at run time) |
| 8 – Page references | ⚠️ REVIEW |
| **Overall** | **❌ FAIL** |

---

## Step 10 – The findings, written in the 5-part format

| ID | Where | Generated | Expected | ATL105 rule | Fix |
|---|---|---|---|---|---|
| **R-07** (former FL-01, REVIEW) | Both files, Segment 101 → `SegmentLength` (line 29) | `035` | `021`, `030` or `035` – SME to confirm | p.223 vs p.226 vs p.227; no Fleet example in the spec | Ask SME/BUYPASS which reading applies |
| **FL-02** | Both files, Segment 102 → `SegmentLength` (line 49) | `033` | `029` | 12.3 p.229 (separator/delimiter rules) | Apply 12.3 counting rules |
| **FL-03** | Step 1, Segment 130 → `EMVCardSequenceNumber` (line 78) | `01` | `001` | E188 p.477: *"Fixed length of three bytes, right-aligned and padded with zeroes"* | Pad to 3; Segment 130 length +1 |
| **FL-04** | Step 1, Segment 130 → `EMVAdditionalInformation` (lines 81–83) | 984 random characters, length `984` | `EMVYES` (or `EMVNOT`), length `006` | E118 p.439 → Appendix T-1 p.701 | Use `EMVYES`/`EMVNOT`; Segment 130 length → `0204` |
| **O31-01** | `reports\traceability_matrix_full.json` | Path `qe_shaped_test_data\…`, `file_exists: true`, step 2 missing | Path `test_data\…`, both steps traced | Delivery contract | Rebuild trace from the delivered files |

**Items to confirm (not errors):** R-01 page 548→555, R-02 placeholder terminal (Yukon), R-04 synthetic fleet card, R-06 Service Level `F` vs `O`, R-09 page 85→368, R-10 Approval Number at run time, R-11 Partial Approval Indicator on reversal, R-15/R-16 sample chip values. Full list: [TC-002173_ATL105_Field_Validation.md §5](./TC-002173_ATL105_Field_Validation.md).
