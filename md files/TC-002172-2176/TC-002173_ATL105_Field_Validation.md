# ATL105 MasterCard Fleet – TC-002173 AI Test Data Defects

**For:** AI Dev team – please validate each defect and record your response in the register (§3).
**Date:** 2026-11-03
**Specification:** BUYPASS Platform ATL105 Message Format Specifications, **Release 2026-4** (October 09, 2026). All page numbers below are **PDF page numbers** in the 2026-4 PDF.
**AI delivery reviewed:** `31-10\mastercard_fleet` (`test_cases\test_cases.jsonl`, `test_data\TD-TC-*.json`)
**Consolidated report (all 5 test cases):** [ATL105_MC_Fleet_TC-002172-002176_Consolidated_Defects.md](./ATL105_MC_Fleet_TC-002172-002176_Consolidated_Defects.md)

---

## 1. Scope

| Item | Value |
|---|---|
| Test case | TC-002173 (BR1_TS1_TC2) – BUYPASS ATL105 MasterCard Fleet, MERCHANT 01 (POS PLACEHOLDER), EMV Contact Chip |
| Objective | Purchase -> Purchase Reversal |
| Template | `T5-PUR-REVERSAL`; message chain `0 -> 8` |
| Test data files | `TD-TC-002173.step1.purchase.json`, `TD-TC-002173.step2.reversal.json` |
| Method | Automated field-by-field validation (`TestDataSpecFieldValidationRunner` with Segment 101 Fleet checks + trained Appendix R/T/I/J oracles), every defect re-verified manually against the 2026-4 PDF |

Message and transaction types covered: step 1: EMV Financial Transaction Request (Prompt Code `0080`); step 2: Financial Transaction Request (Prompt Code `8080`). Card type `080` (MasterCard fleet), entry mode chip contact `05`.

### Result categories

| Result | Meaning |
|---|---|
| **DEFECT** | A value breaks an ATL105 rule, or the data cannot prove what the test case claims. Must be fixed. |
| **REVIEW** | The data may be acceptable, but something must be confirmed (spec gap, placeholder, citation). |
| **INFO** | Note for the wire-message builder; not an error in the JSON. |

---

## 2. Summary

| Measure | Value |
|---|---|
| Automated checks | PASS **319** / FAIL **10** / REVIEW **14** / N/A **35** (FAIL counts each failing check; several checks report the same defect) |
| Defect types | **4** (FL-02 – FL-04, O31-01); FL-01 moved to review item R-07 |
| Review items | **16** (§5) |
| Overall | **FAIL** |

FL-01 – FL-04 (FL-01 now a review item, R-07) are generator rules, not specific to this test case: the same values appear in all five Fleet EMV test cases reviewed (TC-002172 – TC-002176).

---

## 3. Defect register

Please fill in the last two columns for each item.

| ID | Defect | Element / field | Files affected | Severity | AI team: Agree / Disagree | AI team: Fix plan / comment |
|---|---|---|---|---|---|---|
| FL-01 | **Moved to REVIEW (R-07):** Fleet Data Segment length `035` – `021` / `030` / `035` depends on spec reading | E84, Seg 101 | 2 of 2 file(s) | REVIEW – SME to confirm | | |
| FL-02 | Product Code Data Segment length `033` instead of `029` | E84, Seg 102 | 2 of 2 file(s) | Medium – wire length wrong | | |
| FL-03 | EMV Card Sequence Number `01` instead of `001` | E188, Seg 130 | Step 1 (EMV request) | High – every EMV request | | |
| FL-04 | EMV Additional Information is 984 random characters instead of `EMVYES`/`EMVNOT` | E191/E192/E118, Seg 130 | Step 1 (EMV request) | High – every EMV request | | |
| O31-01 | Traceability matrix points to `qe_shaped_test_data/` (not delivered) with `file_exists: true`; step 2 not traced | `reports/traceability_matrix_full.json` | Trace row for TC-002173 | High – traceability unusable | | |

---

## 4. Defects in detail

Each defect lists **where**, **generated vs expected**, **the ATL105 rule** and **how to verify** it.

### FL-01 – Fleet Data Segment (Segment 101) length is `035` – **REVIEW (not a confirmed defect): `021` / `030` / `035` to be confirmed by SME (R-07)**

> **Reclassified to REVIEW (2026-11-03).** After re-checking the 2026-4 spec, the correct Segment 101 length cannot be proven from ATL105 alone:
> - **p.226** (12.2, Fleet segment note): *"All fields are separated by Field Separators. When a field is not populated, still send the Field Separator."* supports keeping every slot (`035`).
> - **p.223** (12.1): *"Any trailing fields within the data segment that are not needed should not be transmitted."* supports `021`, but it is written in the Segment 100 section and uses "should", not "must". It is the only trailing-field rule in the whole spec.
> - **p.227** (12.2, fields 14–18): Fleet Tag 1–5 *"Sent only in Auth Completion message"* supports leaving the 5 Fleet Tag slots out (`030`).
> - The spec has **no worked Fleet segment example** (Appendix B, p.505–509, has Segments 100, 102 and 111 only).
> - The project's own KB (`kb/segment-101`) lists trailing-field omission as an open **SME TBA** item.
>
> So `021`, `030` and `035` are all defensible readings. FL-01 is now tracked as review item **R-07** (SME/BUYPASS to confirm) and is no longer counted as a defect. The analysis below is kept for the SME discussion.

| File | Line | Generated | Expected |
|---|---|---|---|
| `TD-TC-002173.step1.purchase.json` | 29 | `035` | `021` |
| `TD-TC-002173.step2.reversal.json` | 29 | `035` | `021` |

| | |
|---|---|
| Calculation | `101`▲`021`▲`0128345`▲`0042`▲ = 4 + 4 + 8 + 5 = **21** (Segment Type, Segment Length, Odometer, Vehicle Number – the last populated field is field 4) |
| How `035` was built | 21 + **14** Field Separators for fields 5–18: 9 empty base fields (Job Number … Vehicle ID#) **plus 5 Fleet Tags**. The TC flags say *"Field Separator still sent (p.226)"* for every unprompted field. |
| ATL105 rule | **12.2, p.226:** *"Segment Length … Identifies the data segment's length, including Segment Type's length and Field Separators."* and *"All fields are separated by Field Separators. When a field is not populated, still send the Field Separator."*<br>**12.2, p.227:** Fleet Tag 1–5 (fields 14–18): *"Sent only in Auth Completion message"*.<br>**12.1, p.223:** *"Any trailing fields within the data segment that are not needed should not be transmitted."*<br>**E84, p.406:** length includes Segment Type and all Field Separators. KB rules SEG101-R-005 / SEG101-R-008 (empty **non-trailing** fields keep their Field Separator). |
| Why `035` is wrong under any reading | Fleet Tags 1–5 are only sent in an Auth Completion message, so their 5 separators can never be on a purchase, reversal or time-out reversal. Even if every empty base field (5–13) kept its separator, the length would be `030`. With trailing empty fields not transmitted (p.223, SEG101-R-008) it is `021`. See R-07. |
| How to verify | Open `TD-TC-002173.step1.purchase.json` line 29, add the field lengths above. |
| Fix | Stop after the last populated field (Vehicle Number) → `021`. Never count Fleet Tag separators outside an Auth Completion. Recompute any message-level totals. |

### FL-02 – Product Code Data Segment (Segment 102) length is `033`, spec arithmetic gives `029`

| File | Line | Generated | Expected |
|---|---|---|---|
| `TD-TC-002173.step1.purchase.json` | 49 | `033` | `029` |
| `TD-TC-002173.step2.reversal.json` | 49 | `033` | `029` |

| | |
|---|---|
| Calculation | `102`▲`029`▲ (8) + `F` (1) + `01` (2) + `400` `U` `01` `\` `21500` `\` `1500` ▲ (18) = **29** |
| ATL105 rule | **12.3, p.229:** *"A Field Separator always follows Segment Type and Segment Length. A Field Separator follows Product Amount when Product Amount is the very last element in the segment … A Product Data Field Delimiter always follows Quantity and Unit Price."* The same counting reproduces the **Appendix B example (p.508)** length `049` exactly. |
| Correct in these files | Product Code `400`, Unit of Measure `U`, Quantity `01` (0 decimals = 1), Unit Price `21500` (2 decimals = $15.00), Product Amount `1500` = 1 × $15.00 = Segment 100 Nonfuel Amount (p.229). |
| Root cause | Same as MasterCard Credit D-08: a Field Separator was counted after Service Level, Number of Products and inside the product data. |
| Fix | Apply the 12.3 separator/delimiter rules → `029`. |

### FL-03 – EMV Card Sequence Number (Element 188) is 2 bytes instead of 3

| | |
|---|---|
| Where | `TD-TC-002173.step1.purchase.json`, `"EMV Request Data Segment" → "EMVCardSequenceNumber"` (line 78) |
| Generated | `01` |
| Expected | `001` |
| ATL105 rule | **Element 188, p.477:** *"Character Type: AN, Maximum Length: 3 bytes. Representation: **Fixed length of three bytes, right-aligned and padded with zeroes**. Space-filled if EMV Tag 5F34 is not provided by the EMV chip card … Valid Codes/Values: 000—099."* 12.20 Field 4 (p.270). |
| How to verify | Line 78 → `"01"` is 2 characters. The chip data contains Tag 5F34 = `01`, so the value is right but the width is wrong. |
| Fix | Zero-pad Tag 5F34 to 3 bytes (`001`), or send 3 spaces when 5F34 is absent. Recompute the Segment 130 length (+1). |
| Note | Same defect as MasterCard Credit D-01 / O31-02 (78 Fleet files / 60 Fleet TCs across the delivery). |

### FL-04 – EMV Additional Information (Element 118) does not contain EMV Table Data

| | |
|---|---|
| Where | `TD-TC-002173.step1.purchase.json`, lines 81–83 |
| Generated | Indicator `001`, Length `984`, Information = 984 random A–Z/0–9 characters (`2M6XFE1UTKNTHGORQ8EW…6PIBBVXF`) |
| Expected | Indicator `001`, Information **`EMVYES`** (or `EMVNOT`), Length `006` (see R-13 for framing) |
| ATL105 rule chain | 1. **E191 (p.479):** `001` = *"EMV table data"* → the indicator is correct.<br>2. **E192 (p.480):** valid `001–985` → `984` is in range, but this is only the generic range.<br>3. **E118 (p.439):** *"When EMV Additional Information Indicator has a value of 001, EMV table data is included here … Please refer to Appendix T."*<br>4. **Appendix T-1 (p.701):** EMV Table Data – *"Maximum Length n6, Len.: 6"*, Request values **`EMVYES`** (device able to receive EMV Table Data) / **`EMVNOT`** (unable). |
| Why E192 = `984` is not the defect | E192 is valid in range and equals the content length. The defect is the **content** of E118: random text is not allowed for indicator `001` at any length. |
| Root cause | TC marks this value `method: format_synthesis` with flag `UNTRUSTED_VALID_VALUES: attribute's valid_values_parsed skipped`. The generator filled the generic 984 maximum instead of applying Appendix T. |
| How to verify | Open `TD-TC-002173.step1.purchase.json` lines 81–83, then Appendix T-1 on p.701. |
| Fix | Use `EMVYES`/`EMVNOT`, set E192 to the resulting length, and recompute the Segment 130 length. With `EMVYES` and no framing, `1181` becomes `0204` (−978 for E118, +1 for FL-03). |

## 4b. Package and traceability defects (O31)

### O31-01 – Traceability matrix references a folder that is not in the delivery

| | |
|---|---|
| Where | `31-10\mastercard_fleet\reports\traceability_matrix_full.json`, trace row for TC-002173 |
| Generated | `qe_shaped_test_data/TD-TC-002173.step1.purchase.json` with `"file_exists": true` |
| Actual delivery | No `qe_shaped_test_data/` folder; the file is `test_data/TD-TC-002173.step1.purchase.json`. `TD-TC-002173.step2.reversal.json` is **never traced**. |
| Rule | `reports/traceability_matrix_full.json` points to `qe_shaped_test_data/TD-TC-…` with `"file_exists": true`, but the delivered package has no `qe_shaped_test_data/` folder (files are in `test_data/`). Only the step 1 file is referenced; step 2 files are never traced. |
| How to verify | Open the matrix, find the `test_data` entry for this TC, and check that the path exists relative to `mastercard_fleet`. |
| Fix | Rebuild the trace from the final delivered paths, one entry per request leg; compute `file_exists` against the delivered package. Same defect as MasterCard Credit O31-01 (Fleet: 249 rows, 320 TD files never traced). |

---

## 5. Review items (data may be acceptable – confirmation needed)

| ID | Item | Applies to | Reference (2026-4 PDF page) | Action / owner |
|---|---|---|---|---|
| R-01 | Table 005 cited as **p.548**; that was its page in 2026-3. In 2026-4 the layout is App. I p.555 and the codes are App. J p.638–639. | All steps | App. I p.555; App. J p.638–639 | AI team: update citations |
| R-02 | Terminal Identifier `JX72948216050257001` is a placeholder (`MERCHANT_PLACEHOLDER`); State Code `72` = **Yukon, Canada** | All steps | E102 p.417; App. D p.517 | Client/BUYPASS: supply the real terminal ID |
| R-03 | Test case status `ready` while the Terminal Identifier and fleet card are placeholders | Test case | E102 p.417 | AI team: do not mark `ready` until real values are supplied |
| R-04 | Account Number is a synthetic Luhn-valid number in the MasterCard fleet range (TC flags `SYNTHETIC_FLEET_CARD`, `AWAITING_CLIENT_VALUE: card type 080 needs a client card profile`) | All steps | E2 p.364; App. E p.522 | Client: supply the fleet test card |
| R-05 | EMV AID `A0000000041010` (MasterCard credit/debit) used for a fleet card; the TC itself records *"EMV AID for MASTERCARD FLEET pending SME (SME-EMV-01)"* | Step 1 | App. R p.697 | SME: confirm the fleet AID |
| R-06 | Service Level `F` (Full serve) on a non-fuel sale (Product Code `400`, no fuel amount). E87 also offers `O` = *"Other/Fuel not present"*. `F` is a valid code. | All steps | E87 p.410 | SME |
| R-07 | Segment 101 trailing separators: the trailing-field rule is written in 12.1 (p.223); the 12.2 note says *"still send the Field Separator"*. Strict reading gives `021`, the most generous base-field reading `030`. `035` (all 18 slots, p.226 note) is also a defensible reading. No Fleet example in the spec; KB marks it SME TBA. **This item replaces defect FL-01.** | All steps | 12.1 p.223; 12.2 p.226–227 | SME |
| R-08 | Fleet prompt set for Product Type 2 (Odometer + Vehicle Number) comes from PIPS p.56, not ATL105; the data matches the TC's declared profile | All steps | PIPS p.56; E64 p.396; E108 p.421 | Client: confirm the fleet card's product type |
| R-09 | Approval Number link cites **p.85** (10.1.2.2 Authorization Only Reversal, type `S`); for Purchase Reversal (`8`) the basis is E5 | Step 2 | E5 p.368; App. G p.546 | AI team: cite p.368 |
| R-10 | Approval Number is the runtime placeholder `<ApprovalNumber from step 1 response>` (TC provisional value `FCKYJH`). The declared Segment 100 length `084` is consistent with a 6-character Approval Number. | Step 2 | E5 p.368; E84 p.406 | Recompute the length after substitution |
| R-11 | Partial Approval Indicator `1` sent on the follow-on leg; ATL105 does not say whether it belongs there | Step 2 | E121 p.440 | SME |
| R-12 | **INFO:** in follow-ons, Account Number and expiry are joined with `=` on the wire | Step 2 | 10.1.8.2 p.94 | Wire builder |
| R-13 | Exact E192 value / E118 framing for Table 001: App. T lists Table ID n3 and Table Length but no width, so it could be `EMVYES` (`006`) or framed | Step 1 | App. T p.701 | BUYPASS/SME |
| R-14 | Packed-BCD 2-byte prefix (`0145`) inside E190 counted in E189 (`147`); matches the App. R example, but the field boundary is not stated | Step 1 | E189/E190 p.477–478; App. R p.697 | SME |
| R-15 | CA Public Key File Checksum `2012091700000100000102171` is a QE sample | Step 1 | E187 p.476 | Host CA key file |
| R-16 | Cryptogram / IAD / ATC / UN / TVR are placeholders; TVR `8000048000` byte 3 *"online PIN entered"* is set although no PIN block is sent; transaction date 9A = `260101` | Step 1 | App. R; EMV Book 3 | Card simulator |

---

## 6. What is correct (passes in this test case's test data)

| Area | Step 1 (EMV request) | Step 2 (follow-on) | Result |
|---|---|---|---|
| Message type; E55 `ATL105` | EMV Financial Transaction Request | Financial Transaction Request | PASS |
| E63 Number of Segments = segments present | `05` (100, 101, 102, 111, 130) | `04` (100, 101, 102, 111) | PASS |
| E78 Prompt Code (App. G p.545–546; App. E `080` MasterCard fleet p.522) | `0080` | `8080` | PASS |
| E2 PAN: Luhn, MasterCard IIN, ≤ 24 | `5560921480341757` | `5560921480341757` | PASS |
| E12 card data (Track 2 after `=`; follow-on = expiry only) – not expired | `29112010399689665712` | `2911` | PASS |
| E58 Nonfuel Amount (≤ 7 digits) = product total | `1500` | `1500` | PASS |
| E86 Sequence Number (follow-on carries the original, p.40 / p.409) | `021731` | `021731` | PASS |
| E5 Approval Number | empty | `<ApprovalNumber from step 1 response>` | PASS (runtime link = REVIEW) |
| E44 `0`; E121 `1`; Terminal ID carried from step 1 | `0` / `1` | `0` / `1` | PASS |
| Segment 100: 17 fields in spec order; Segment Length | `094` | `084` | PASS (step 2 = REVIEW, runtime Approval Number) |
| Segment 101: 18 fields in spec order; Type `101`; Odometer N ≤ 8; Vehicle Number N ≤ 10; other fields and Fleet Tags empty; Product Type 2 prompts; no Segment 145 | Odometer `0128345`, Vehicle `0042` | Odometer `0128345`, Vehicle `0042` | PASS (length: see R-07, former FL-01) |
| Segment 102: code `400`, UoM `U`, qty × price = amount, total = Segment 100 | `400` `01` × `21500` = `1500` | `400` `01` × `21500` = `1500` | PASS (length = FL-02) |
| Segment 111: Table 005 `051` (contact, PIN capable), Table 031 `12`, Segment Length `026` | T005=`051`, T031=`12` | T005=`051`, T031=`12` | PASS |
| Segment 130 (EMV): E187 N25; E189 `147` = chip bytes; TLV well-formed; AID A0000000041010; 9F02 = amount; 9C `00`; 5F2A/9F1A `0840`; 5F34 = E188 | present | omitted – correct on reversals (p.161) | PASS (FL-03/FL-04 aside) |
| Message length ≤ 4,000 | yes | yes | PASS |
| TC `rule_checks` / `link_defs`; TD values = TC request values | all match | all match | PASS |

---

## 7. Generator fix checklist (to prevent repeats in the next run)

| # | Rule for the generator | Fixes |
|---|---|---|
| 1 | Pad fixed-length AN fields to their full width: E188 → 3 bytes (`001`). | FL-03 |
| 2 | Never synthesize free text for coded fields; apply the appendix allowed values (App. T: `EMVYES`/`EMVNOT`). Do not skip `valid_values_parsed`. | FL-04 |
| 3 | Segment 101: count separators only up to the last populated field; never emit or count Fleet Tags outside an Auth Completion message. **Apply only after SME confirms R-07.** | R-07 (former FL-01) |
| 4 | Calculate segment lengths with the exact separator rules of each segment (Seg 102: FS after type/length, `\` after quantity/price, FS/`\` after amount). | FL-02 |
| 5 | Recompute Segment 130 and message totals after fixing E188/E118. | FL-03, FL-04 |
| 6 | Cite 2026-4 page numbers and verbatim quotes. | R-01, R-09 |
| 7 | Build traceability from the final delivered paths, one entry per request leg; compute `file_exists` against the package. | O31-01 |

---

## 8. Affected files by defect

| ID | Files |
|---|---|
| FL-02 (+ R-07 = former FL-01) | `TD-TC-002173.step1.purchase.json`, `TD-TC-002173.step2.reversal.json` |
| FL-03, FL-04 | `TD-TC-002173.step1.purchase.json` |
| O31-01 | Trace row for TC-002173; `TD-TC-002173.step2.reversal.json` untraced |

### How to re-run the validation after fixes

From `regression-artifact-validator` (Fleet checks are in `TestDataSpecFieldValidationRunner`):

```powershell
java -cp <target\classes;jackson jars> com.coreauth.validator.canonical.TestDataSpecFieldValidationRunner "<mastercard_fleet\test_data>" "<mastercard_fleet\test_cases\test_cases.jsonl>" <output dir> TC-002172 TC-002173 TC-002174 TC-002175 TC-002176
```
