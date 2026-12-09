# Detailed Defect Report — AI Dev Team Run 24-11 (Mastercard)

| Item | Value |
|---|---|
| Report date | 25 November 2026 |
| Delivery analysed | `C:\Users\F5QGZOJ\Downloads\run_set_24_11_mastercard` |
| Builds | Mastercard Credit `mastercard-credit-generated-491d46d2cd`; Data Element Validation `…-22a9bc2f26`; Terminal & Host Operations `…-6a83879d81` (run `20261124T160611536045Z`, state **CANDIDATE**) |
| Specification baseline | BUYPASS ATL105 Message Format Specifications **2026-4** (09 Oct 2026); page numbers refer to this version |
| Method | Independent static validation of every test case, every wire test-data file and every sidecar; producer verdicts not reused as evidence; highest-impact claims re-checked by a second reviewer |
| Evidence | [MC_Credit_24-11_Validation_Evidence](./MC_Credit_24-11_Validation_Evidence/) — [defect_register.csv](./MC_Credit_24-11_Validation_Evidence/defect_register.csv) (one row per defect × case), [findings.csv](./MC_Credit_24-11_Validation_Evidence/findings.csv) (one row per finding × leg), [case_disposition.csv](./MC_Credit_24-11_Validation_Evidence/case_disposition.csv) (all 1,993 cases), [defect_summary.json](./MC_Credit_24-11_Validation_Evidence/defect_summary.json), validators [validate_run.py](./MC_Credit_24-11_Validation_Evidence/validate_run.py) and [build_register.py](./MC_Credit_24-11_Validation_Evidence/build_register.py) |

---

## 1. Executive summary

**Verdict: not acceptable for execution or sign-off.** The package is structurally well linked — every referenced data file and sidecar exists, all JSON parses, flows carry the right legs, positive messages are correctly framed — and many earlier defects are fixed. However, **316 of 1,993 test cases (15.9%) carry at least one confirmed defect**, concentrated in boundary tests, negative-test carriers and follow-on (reversal/cancellation/completion) data.

| Measure | Mastercard Credit | Data Element Validation | Terminal & Host Ops | Total |
|---|---:|---:|---:|---:|
| Test cases | 973 | 813 | 207 | **1,993** |
| Test-data legs validated | 1,522 | 812 | 46 | **2,380** |
| Cases with ≥1 confirmed defect | **188** (19.3%) | **128** (15.7%) | 0 | **316** |
| Cases with review items only | 297 | 96 | 36 | 429 |
| Cases with no finding (not a certification) | 488 | 589 | 171 | 1,248 |
| Producer status `ready` | 1 | 67 | 6 | 74 |
| `ready` cases with a confirmed defect | 0 | 0 | 0 | 0 |
| Negative cases with more than one fault on the wire | 40 of 271 | 54 of 642 | – | **94** |

**Most important problems (fix first)**

1. **Boundary tests do not test their boundary** (DEF-01, DEF-02 — 49 cases). 37 boundary cases never put the claimed value on the wire (e.g. "Terminal Identifier at 22 bytes" sends 13 bytes; "Nonfuel Amount at 7 bytes" sends no amount at all). 12 use invalid values (Information Byte `A`; 8-digit amounts that MasterCard does not allow).
2. **Negative tests that cannot prove their fault** (DEF-03, DEF-04 — 24 cases): 9 negatives carry no violation, 3 rest on a false premise and equal an approved request, 1 has no test data, 11 "omitted" trailing-field cases still transmit the field.
3. **Negative carriers with extra, unintended faults** (DEF-06 … DEF-12 — 94 multi-fault negatives): chip/contactless carriers with expiry-only card data, Account Number `TOTALS REQUEST`, Segment 130 length that ignores the chip data, broken Seg 111 framing, foreign segments with an empty Segment Type, random 984-byte EMV payloads. A decline from such a case cannot be attributed to the targeted rule.
4. **Follow-ons of keyed / Credential-on-File / fallback-to-manual originals send MMYY** instead of the YYMM storage format named on p.94-95 (DEF-05 — 109 cases, 127 legs; 27 more cases on Mail/Phone Reversal and Void of Return need SME scoping). Previously reported (20-11 Finding 3); the dev team turned it into an SME question but still ships the old format.
5. **Context coherence**: unattended CAT fuel transactions carry EMV Terminal Type 9F35 = `22` (attended) (DEF-13 — 57 cases); MOTO COF follow-ons switch Table 030 from `2100` to `0100` (DEF-14 — 10 cases); impossible decision-table combinations such as offline PIN on magnetic stripe (DEF-15 — 6 cases); split-tender step 2 lacks the 9F02 runtime link in its sidecar (DEF-16 — 6 cases).

**Corrections to the earlier analysis report** (`AI_TEAM_RUN_24_11_MASTERCARD_TESTCASE_TESTDATA_ANALYSIS.md`, now annotated):

- **TC-000138 / TC-000183 are not test-data defects.** Their Track 1 data follows Element 12 (p.371: Card Discretionary Block Data is "the data after the first ^"), so `/` and `^` are legitimate. The producer's `FORMAT_INVALID` reject is a **verifier defect** that blocks two valid cases (TL-01).
- **TC-001012 is a real defect**, not a check mismatch: `Nonfuel Amount = 00000001` has 8 digits; MasterCard allows 7 (E58 p.393). The producer verifier was right (DEF-02).
- **TC-001957 / TC-001961** are blocked by an inapplicable "Nonfuel Amount" parameter on a Totals-only flow; their Totals Date is correctly runtime-linked (TL-02).

---

## 2. Scope, method and severity

**In scope:** all three packages — test-case records, 2,380 wire test-data files, their sidecars, delivery contract, manifests and traceability outputs.

| Area | Checks (implemented in `validate_run.py`) |
|---|---|
| Wire structure | Number of Segments; Segment Type fixed values; Segment Length for Seg 100 (E84, trailing-field rule p.223), Seg 111 (App. I), Seg 130 (p.270-271, chip data counted in bytes), Seg 102, Seg 105 (p.235-237); table length vs data; duplicate table IDs |
| Field formats | Prompt Code (App. G), Information Byte (E44), Terminal ID, PAN (12-19 digits, Luhn, MasterCard IIN), Card Discretionary Block Data by entry mode (E12), PIN block, amounts (E41/E58/E99/E17 incl. MasterCard 7-digit limit), Sequence Number, Approval Number, Partial Approval Indicator, Tables 005/030/031 (App. J, App. Q) |
| Scenario semantics | Entry mode vs scenario; transaction type vs leg role; attended vs customer-activated (App. G 4/5) vs Table 030 vs EMV 9F35; Seg 130 for chip reads; 9F02 = amount, 9C vs transaction type, CVM vs PIN block; segment applicability (p.168-169, p.206-207); fuel/cash fields vs context |
| Flow linkage | Follow-ons keep Sequence Number, Terminal ID, PAN, entry mode (90→02), Table 030; Approval Number present and runtime-linked; TOR amount; follow-on expiry format (p.94-95) |
| Test-case intent | Negative trigger on the wire and the *only* fault; omitted vs sent-empty; boundary value present and valid; decision-table claims realised; negative identical to an approved positive |
| Oracle & status | Name vs expected response code (E83 p.403-405); partial approval `F`; ready vs awaited inputs |
| Traceability | 6,683 ATL105 `spec_basis` quotes located on the cited page (±1); BR/scenario references; manifest completeness |
| Cross-case | Sequence-number reuse per terminal; terminal-capability consistency per terminal |

**Not claimed:** host/simulator execution; cryptographic validity of EMV data and PIN blocks; correctness of client-supplied values. Fields declared `awaiting_client_value` are not treated as defects unless the case's own claim depends on them. EMV chip data is treated as a template: contactless legs reuse the contact-chip tag set (no 9F6E/9F66/9F7C) — not a spec violation (App. R lists tags as applicable), but real contactless data must be supplied before execution.

**Severity:** **High** — the case cannot prove its objective or breaks a mandatory ATL105 rule. **Medium** — data incoherent with the stated scenario or wrong in a bounded set of conditions. **Low** — redundant or cosmetic. **Review** — needs a BA/SME/BUYPASS decision.

**Independent review:** a second reviewer re-checked ten high-impact claims against the raw files and spec. Seven were confirmed; three were narrowed and are reflected here — mid-segment "omitted" fields (OBS-01), follow-on types not named on p.94-95 (RV-02), and Table 005 values declared as client placeholders (RV-04, RV-06).

---

## 3. Defect summary

| ID | Sev | Defect | Cases | Legs | Package(s) | Prior report |
|---|---|---|---:|---:|---|---|
| DEF-01 | High | Boundary test does not carry the boundary value it claims | 37 | 37 | DE 36, Credit 1 | New |
| DEF-02 | High | Positive boundary uses an invalid value (IB `A`; 8-digit MasterCard amounts; EMV indicator `000`) | 12 | 12 | DE 11, Credit 1 | 20-11 F13 / V19-06 — still open |
| DEF-03 | Medium | Trailing Seg 100 field "omitted" is still transmitted — omission not realised | 11 | 11 | DE 10, Credit 1 | New |
| DEF-04 | High | Negative has no trigger, a false premise, or no test data | 13 | – | DE 10, Credit 3 | 20-11 F32; producer self-flagged |
| DEF-05 | High | Follow-on of keyed/COF/fallback original sends MMYY instead of YYMM | 109 | 127 | Credit | 20-11 F3 / V19-08 — still open |
| DEF-06 | High | Card-read negative carrier sends expiry-only card data | 27 | 27 | DE 25, Credit 2 | 20-11 F7 / V19-03 — open in negatives |
| DEF-07 | Medium | Account Number literal `TOTALS REQUEST` in financial negatives | 3 | 3 | DE | New |
| DEF-08 | High | Seg 130 length ignores chip data when EMV Chip Data Length is mutated | 12 | 12 | DE 11, Credit 1 | N17-05 / V19-07 — still open |
| DEF-09 | High | Variable Information mutations break Seg 111 framing | 3 | 3 | DE 2, Credit 1 | New |
| DEF-10 | High | Foreign/skeleton segments in negative carriers | 3 | 3 | Credit | N17-06 — open in negatives |
| DEF-11 | Medium | EMV Additional Information carriers violate Appendix T | 12 | 12 | DE | New |
| DEF-12 | Medium | Data-element carriers contradict MasterCard-credit rules | 9 | 9 | DE | New |
| DEF-13 | Medium | EMV 9F35 = `22` (attended) in unattended CAT context | 57 | 59 | Credit | New |
| DEF-14 | Medium | MOTO COF follow-on changes Table 030 presentation 2100 → 0100 | 10 | 12 | Credit | V19-09 — partly open |
| DEF-15 | Medium | Impossible decision-table combination | 6 | 6 | Credit | N17-08 / D-13 — still open |
| DEF-16 | Medium | Split-tender step 2: 9F02 runtime link missing from sidecar | 6 | 6 | Credit | N17-11 / D-06 — partly open |
| OBS-01 | Low | Mid-segment "omitted" negatives duplicate the "sent empty" negatives | 101 | 101 | DE 97, Credit 4 | New |

Cases can belong to several families; the 316 total counts each case once. Full lists: [defect_register.csv](./MC_Credit_24-11_Validation_Evidence/defect_register.csv).

---

## 4. Detailed defects

### DEF-01 — Boundary test does not carry the boundary value · High · 37 cases

Boundary cases named "*X exactly at its documented maximum length (N bytes) / range minimum / range maximum is accepted*" send a normal value or no value. The requests are not necessarily invalid; the defect is that the boundary is never exercised, so a pass proves nothing.

| Element claimed | Cases | Example | Claimed | On the wire |
|---|---:|---|---|---|
| Terminal Identifier | 12 | TC-000981, TC-001074, TC-001155 | 22 bytes | `JX41894821001` (13 bytes); no client substitution declared |
| Totals: Card Type Total Count/Amount, Card Label, Grand Total | 9 | TC-001124, TC-001126, TC-001132, TC-001137 | e.g. Grand Total 99999999 | `00000000`, or no category section |
| Pump/Lane, Fuel, Nonfuel, Tax, Cash amounts | 5 | TC-000997, TC-001003, TC-001009, TC-001014, TC-001021 | 2 / 8 / 7 / 8 / 8 bytes | **Field omitted** — generator flag: `'00000000' not in 1-99999999 … optional element omitted` |
| EMV Chip Data Length (range 0 / 999) | 2 | TC-001439, TC-001440 | `000` / `999` | `147` |
| EMV Additional Information / Length | 4 | TC-001455, TC-001456, TC-001458, credit **TC-000968** | 1 / 985 / 984 bytes | `006` / `EMVYES` |
| Variable Information Length (range 1 / 999) | 2 | TC-001220, TC-001221 | `001` / `999` | `003`, `002`, `010` |
| Account Number, CDBD, Text Data Length | 3 | TC-000988, TC-000991, TC-001198 | 24 / 51 / 3 bytes | 16 / 15 / empty |

Example — TC-001009 "Nonfuel Amount exactly at its documented maximum length (7 bytes) is accepted": the purchase has **no amount field** but expects approval `0`.
**Fix:** generate the boundary value in the element's own layout (e.g. `9999999` for a 7-digit MasterCard amount); never fall back to omission; declare client-owned boundaries (e.g. a 22-byte TID) as `awaiting_client_value`. Add a release check "boundary element present with the claimed length/value".

### DEF-02 — Positive boundary uses an invalid value · High · 12 cases

| Problem | Cases | Rule |
|---|---|---|
| Information Byte `A` in "exactly at its documented maximum length (1 byte) is accepted" | TC-000973 (credit), TC-000976, TC-001069, TC-001150, TC-001283, TC-001335 | E44 p.386: `?`, `0`, `1` only |
| 8-digit amounts (`00000001`, `99999999`, `09999999`) expected to be accepted | TC-001006, TC-001007 (Fuel), TC-001012 (Nonfuel), TC-001018, TC-001019 (Tax) | E41 p.385, E58 p.393, E99 p.415: 7 bytes for all card types except American Express |
| EMV Additional Information Indicator `000` with a 984-byte random payload | TC-001444 | E191 p.479 / App. T p.701: `001` only |

**Impact:** a valid host should decline these "positive" cases. **Fix:** derive positive boundaries from the valid domain *and* the network maximum. Still open from 20-11 Finding 13 / V19-06.

### DEF-03 — Trailing Seg 100 field "omitted" is still transmitted · Medium · 11 cases

"Required field Partial Approval Indicator omitted" cases: credit TC-000946; DE TC-001600, TC-001634 … TC-001638, TC-001644, TC-001672 … TC-001674.
**Evidence:** TC-000946 sends Approval Number, Local Date/Time and Partial Approval Indicator as empty fields; Seg 100 length `071` counts their three separators. A non-transmitted trailing field gives `068`.
**Rule:** p.223 — "Any trailing fields within the data segment that are not needed should not be transmitted"; omitting the last field is therefore representable and different from sending it empty.
**Fix:** for trailing targets, drop the field and the empty fields before it, and recompute the length. (For mid-segment fields see OBS-01.)

### DEF-04 — Negative with no trigger, a false premise, or no data · High · 13 cases

| Group | Cases | Evidence |
|---|---|---|
| No violation on the wire | TC-001230 … TC-001238 (9) | "Required field Variable Information Indicator / Length / Variable Information sent empty" — normal tables (e.g. `005/003/051`) are sent; producer verifier also reports `VACUOUS_NEGATIVE_TEST` |
| False premise; request equals an approved positive | TC-000950, TC-000963, TC-000972 | "NFC Payment Tokenization Data Segment omitted where requires it" on an EMV contact purchase; "EMV Request Data Segment omitted where requires it" on **chip fallback** and **magnetic stripe** purchases. Seg 123 is required only for NFC-tokenized transactions and Seg 130 only for EMV chip reads (p.168, p.206). Requests are identical (volatile fields normalised) to approved TC-000001, TC-000248, TC-000110; the producer's own build manifest lists these as contradictions |
| No test data | TC-001227 | "Variable Information Length one more than the length of Variable Information" — no file, status `blocked_no_test_data` |

**Fix:** generate the stated mutation, or remove the case; generate "segment omitted" negatives only where the segment is required for that entry mode.

### DEF-05 — Follow-on expiry of keyed / COF / fallback-to-manual originals stays MMYY · High (disputed) · 109 cases, 127 legs

**Evidence:** TC-000219 step 1 (keyed purchase, Table 005 `011`) sends `0928` (MMYY — correct for keyed entry, E12 p.372). Step 2 (purchase reversal) sends `0928` again; the storage format would be `2809`.
**Rule:** p.94-95 (10.1.8.2): "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (**Storage format – YYMM**) … This scenario applies only to … Credit Completions, Credit POS Purchase Reversals, Credit Time Out Reversals, Credit POS Cancellations, Credit Cancellations."
**Scope:** only transaction types named in that list are counted here — TOR 43 legs, cancellation 38, completion 26, purchase reversal 17, void 3; originals Manual 48, Credential on File 47, Chip Fallback (79) 32; 63 positive and 46 negative cases (28 negatives have this as their only extra fault). Mail/Phone Reversal (`C`) and Void of Merchandise Return (`U`) follow-ons show the same pattern but are not named on p.94-95 → RV-02.
**Status note:** every affected case carries the dev note "SME_QUESTION: card data form of a follow-on of a keyed original … is not stated by the spec; the keyed form is sent"; all are `requires_review` (95) or `pending_sme` (14). Follow-ons of track-read originals are already correct (no mismatch found). **Action:** obtain a one-line BUYPASS confirmation, then send YYMM.

### DEF-06 — Card-read negative carriers send expiry-only card data · High · 27 cases

**Evidence:** TC-000984 (DE, Terminal ID over max) uses an EMV contact carrier (Table 005 `051`, Seg 130 present) with `CardDiscretionaryBlockData = 1029`. Same pattern (entry `05`, `07` or `91` with expiry-only data) in DE TC-000985, TC-000986, TC-000987, TC-000989, TC-001055 – TC-001060, TC-001597, TC-001598, TC-001620, TC-001621, TC-001625, TC-001626, TC-001641, TC-001642, TC-001663 – TC-001668 and credit TC-000953, TC-000970.
**Rule:** E12 p.371 — a card read sends the track (equivalent) data after `=` (YYMM + service code + discretionary data); expiry-only data belongs to keyed entry.
**Impact:** each negative carries a second fault besides its target. Positive legs are clean, so the defect is confined to the negative-carrier builder.

### DEF-07 — Account Number `TOTALS REQUEST` in financial negatives · Medium · 3 cases

TC-000990, TC-000992, TC-001048 (Card Discretionary Block Data mutations) send `AccountNumber = "TOTALS REQUEST"` — the loyalty-totals literal of E2 (p.366), not a card number. **Fix:** always use the scenario card for financial carriers.

### DEF-08 — Seg 130 length ignores the chip data when EMV Chip Data Length is mutated · High · 12 cases

**Evidence:** credit TC-000949 "EMV Chip Data Length sent empty": the 147-byte chip data is still sent but Seg 130 length is `0054` (rendered length 201). DE TC-001434 (`EMVChipDataLength = 0000`): declared `0058`, rendered 205. Also TC-001436/37/38, TC-001464/65/66, TC-001645, TC-001675/76/77.
**Rule:** p.270 — Segment Length includes every field and separator; chip data is binary (counted in bytes). Positive legs are correct (e.g. TC-000001 `0204`).
**Root cause:** the generator derives the chip-data contribution from the *declared* length instead of the bytes sent. Still open from N17-05.

### DEF-09 — Variable Information mutations break Seg 111 framing · High · 3 cases

TC-001222 / credit TC-000960 ("Variable Information one byte over its documented maximum length") and TC-001223 (character type): Table 005 carries about 983 bytes with its **table length field empty**, and Seg 111 length is `1019`/`1018` — off by one and beyond the segment's 999-byte maximum and 3-digit length field (p.168).
**Fix:** keep the table length consistent with the data sent; choose an over-length that fits within the segment limits, or test the segment limit separately.
Related carrier issues that depend on client placeholders or valid-but-odd values are in review (RV-04: appended Table 005 placeholders; RV-06: Table 005 rewritten to `000`).

### DEF-10 — Foreign / skeleton segments in negative carriers · High · 3 cases

| Case | Target | Extra faults |
|---|---|---|
| TC-000954 | Product Code character type | Seg 102 skeleton: `SegmentType ""`, only `ProductCode = 00#`, other product fields absent; length `014` vs 11 rendered |
| TC-000964 | Purchase Code over max (16) | Seg 104 (purchase card) on a MasterCard credit return; `SegmentType ""` |
| TC-000971 | Loyalty Track 2 Data over max (38) | Seg 108 is **not allowed** in an EMV Financial Transaction Request (p.206-207); `SegmentType ""` |

Positive legs carry no inapplicable segments — the N17-06 issue survives only here.

### DEF-11 — EMV Additional Information carriers violate Appendix T · Medium · 12 cases

App. T (p.701): request table `001` has a fixed length of 6 and values `EMVYES` / `EMVNOT`. Indicator and "sent empty" negatives TC-001443 … TC-001447, TC-001470 … TC-001472, TC-001647, TC-001681 … TC-001683 carry a **984-byte random payload** with length `984`; boundary TC-001444 also uses indicator `000` (DEF-02). Meanwhile the real max-length boundaries (TC-001458, credit TC-000968) send only `EMVYES` (DEF-01) — the 984-byte value landed in the wrong cases.

### DEF-12 — Data-element carriers contradict MasterCard-credit rules · Medium · 9 cases

| Case(s) | Type | Problem | Rule |
|---|---|---|---|
| TC-001602, TC-001651 | **Positive** "Maximal field-inclusion profile is accepted" | Cash, Pump/Lane, Fuel and Tax amounts and Local Date/Time on an original purchase; TC-001651 also a PIN block with signature CVM (9F34 `5E0302`) and 9C `09` | p.160 (no cashback for MasterCard credit); E49 p.388 |
| TC-001024, TC-001025 | Boundary "Cash Amount … is accepted" | Cash Amount on MasterCard credit; 9C `09` | p.160 |
| TC-001035 | Boundary "Approval Number at 6 bytes" | Approval Number `AAAAAA` on an original purchase makes it a preauthorized capture without authorization | E5 p.368 |
| TC-001039 | Boundary "Local Date and Local Time at 10 bytes" | `0000000000` (invalid MMDDYYHHMM) on an original purchase | E49 p.388 |
| TC-000994 | Boundary "Encrypted PIN Block at max length" | PIN block with signature CVM | 10.14.3 |
| TC-001046, TC-001047 | Negative "Seg 100 length ±1" | Built on the maximal carrier → five extra faults | – |

### DEF-13 — EMV Terminal Type contradicts the unattended CAT context · Medium · 57 cases (59 legs)

**Evidence:** TC-000808 "SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved": Transaction Type `4` (customer-activated), Table 030 `1000000007` (unattended fuel machine, App. Q p.693) — but EMV **9F35 = `22`** (attended). All EMV legs in PETROLEUM-UNATTENDED (45 cases) and MCC 5542 (12) share this attended template (40 positive cases). The sidecar marks the chip data `platform_default`, not awaiting client replacement.
**Fix:** derive 9F35 (and 9F33) from the acceptance context (unattended `24`/`25`/`26`).

### DEF-14 — MOTO COF follow-ons switch Table 030 presentation · Medium · 10 cases (12 legs)

**Evidence:** TC-000413 "Credential on File Mail/Phone Purchase (no response), then Time-out Reversal": original Table 030 `0102100004` (presentation `2100` = mail/telephone order, App. Q p.696); TOR `0100100004` (presentation `0100` = customer present). Same in TC-000410, 415, 416 (TOR) and TC-000614, 615, 618, 620, 621, 622 (cancellation). A follow-on reverses the same transaction and should carry the original's POS condition. All 10 are `pending_sme`.

### DEF-15 — Impossible decision-table combinations · Medium · 6 positive cases

TC-000134 (magnetic stripe, entry 90), TC-000179 (contactless MSR, 91), TC-000223 (keyed, 01), TC-000275 (fallback, 79) and TC-000368 (mobile, 82) claim "with cvm = offline_pin → approved"; offline PIN is chip-verified (10.14.3 p.162) and the requests carry no EMV or PIN data. TC-000228 claims "Manual / Keyed … with track = 1" but sends keyed MMYY data. Still open from N17-08 / D-13. **Fix:** prune decision-table rows by entry-mode feasibility.

### DEF-16 — Split-tender step 2 lacks the 9F02 runtime link in its sidecar · Medium · 6 positive cases

**Evidence:** TC-000031 step 2 sends `NonfuelAmount = 750` (stand-in for the remaining balance) and 9F02 = `000000000750`. The test case's step-2 runtime substitutions declare both the Nonfuel Amount and the **EMV Chip Data tag 9F02** links, but the sidecar's executable `valueSubstitutions` lists only Nonfuel Amount. Per the delivery contract the harness replaces runtime values from the sidecar, so 9F02 keeps the stand-in when the real balance differs. Also TC-000085, TC-000431, TC-000453, TC-000861, TC-000872.

### OBS-01 — Mid-segment "omitted" negatives duplicate "sent empty" negatives · Low · 101 cases (14 `ready`)

For a mid-segment field, ATL105 always sends the Field Separator even when the field is not populated (p.223 Seg 100; p.270 Seg 130), so "Required field X omitted" (e.g. TC-001595, Information Byte) produces the same field framing as "Required field X sent empty" (TC-000978). These cases are valid but add no distinct coverage. **Action:** merge them with the empty-value cases, or — if field misalignment is a real test objective — define it explicitly as a separate structural fault.

---

## 5. Producer verification and status defects (tooling)

| ID | Cases | Finding | Effect |
|---|---|---|---|
| TL-01 | TC-000138, TC-000183 | Verifier rejects spec-conformant Track 1 data (`TEST/CARDHOLDER^3005…`, 49 combined characters, within the 76 limit) as "outside AN" — E12 p.371 defines Track 1 CDBD as the data after the first `^` | Two valid positives `blocked_verification` (**correction of the earlier report**) |
| TL-02 | TC-001957, TC-001961 | Totals-only flows blocked by `PARAMETER_NOT_PLACED: Nonfuel Amount` — no financial leg exists. The runtime-linked Totals Date uses stand-in `111111` ("totals since last 999999", E105 p.420) rather than a format-valid MMDDYY | Blocked by an inapplicable check |
| TL-03 | TC-001055 … 1057, TC-001619 … 1623, TC-001663 … 1665 (11) | Verifier cannot read transaction/card dimensions once Prompt Code is empty or omitted (`RULE_CHECK_UNEVALUABLE`) | Blocked; 8 of the 11 also carry DEF-06 |
| TL-04 | 11 | Producer and independent validation **agree** on TC-001230 … 1238 (vacuous), TC-001227 (no data), TC-001012 (8-digit amount) | Confirms DEF-04 / DEF-02 |
| TL-05 | build | Build CANDIDATE; acceptance gates false; producer audit reports 7 high + 86 medium findings whose row-level evidence is among the 45 manifest files missing from the delivery | Audit cannot be triaged |

---

## 6. Items requiring BA / SME / BUYPASS decision (not counted as defects)

| ID | Cases | Item | Recommendation |
|---|---:|---|---|
| RV-01 | 93 | Preauthorized completions omit Local Date and Local Time; E49 p.388 says it "is only sent in a POS and CAT Capture transaction" and identifies the preauthorized transaction | Confirm whether LDT is expected on completions |
| RV-02 | 27 | MMYY expiry copied on Mail/Phone Reversal (`C`, 14 legs) and Void of Merchandise Return (`U`, 18 legs) follow-ons — not named in the p.94-95 list | Include in the BUYPASS question for DEF-05 |
| RV-03 | 171 | Hardware/Software/Firmware versions are random 8-character values not declared as client inputs (credit 74, DE 86, ops 11) | Mark as `awaiting_client_value` |
| RV-04 | 19 | Provisional client values not in the element's own layout (contract breach): PIN blocks random alphanumeric (e.g. TC-000040); appended Table 005 placeholders `2`/`W`/`D`/`C`/`N`/`T` with length `001` (TC-001210 … 1214, TC-000961, TC-000962). The entry mode should come from the scenario, not the client | Use n3 / hex layouts; generate Table 005 from the scenario |
| RV-05 | 6 | "Mail/Phone Authorization Only sent with entry mode 05/07/02/91/79/82 (not supported)" (TC-000606 … 611): premise not located in ATL105; 606/607 also send a chip entry without Seg 130 / Table 030 | Confirm premise or retire |
| RV-06 | 7 | Variable Information Length tests rewrite the EMV carrier's Table 005 to `000` (unspecified) while Seg 130 stays (TC-001215 … 1221) — valid code, but the chip context is lost | Keep the scenario's entry mode |
| RV-07 | 22 | Operations: 5 `ready` cases without an asserted response code; 17 negatives whose trigger needs client/host set-up | Supply client data / assert oracle |
| RV-08 | 7 | Operations device checkpoints cite garbled PDF table fragments (e.g. TC-001885 "6 194 CA Public 53 9,999 R …", with an unrelated open item) | Re-extract citations |
| RV-09 | 3 | Magnetic-stripe carriers with entry `02` and expiry-only data (TC-000952, TC-001619, TC-001624) | Confirm intended track data |
| RV-10 | 8 | Trailing fields in Seg 116/118/119/130/132 claimed "omitted" but sent empty (e.g. TC-001649, TC-001706) | Confirm each layout's trailing-field rule |
| RV-11 | 166 | Credit negatives with FLAG-tier expected results ("declined (to confirm)"). TOR premises are grounded (p.40/45: a TOR is declined as unmatched, or when the original is already reversed); cancellation/void duplicates and sequence/terminal mismatches are not | Confirm outcomes before execution |
| RV-12 | 84 | Issuer-decline negatives depend on client decline cards | Client input |

---

## 7. Coverage and traceability gaps

| ID | Gap | Evidence |
|---|---|---|
| CT-01 | Acceptance not met | `build_manifest.json`: CANDIDATE; host test cases, negative share, unclaimed, composition gaps, request/response table coverage, parity, themes and all-verified-pass gates **false**; 442 composition gaps; 134 of 1,752 duties met (7.6%). Root `TRACEABILITY.md` gate **FAIL** |
| CT-02 | Unplanned scenarios | 96 of 196 credit scenarios awaiting SME; 14 DE segment scenarios with "no check planned" (Seg 101, 102, 103, 104, 108, 110, 113, 114, 123, 135, 145, 151, 153, 156); DE check classes not generated (field separator, VI sub-table, EMV TLV, prose-conditional fields, sub-field position); DE 720 of 1,616 rules tested; Ops 66 of 82 |
| CT-03 | ATL105 behaviours with no test | No entry mode 80 (chip fallback to swipe), 86 or 95; no Table 031 `07` (contactless-MSR-only terminal); flow-doc items not generated include EMV fallback to magnetic stripe, communication failure, expired card, reconciliation, void refund. (Authorization Only reversal **is** covered — p.85 defines it as Transaction Type `S`, generated as Authorization Only → Cancellation.) |
| CT-04 | Coverage report understates coverage | `client_flow_coverage.csv` marks Purchase Reversal, Timeout Reversal, Declined and Partial Approval `not_generated` although matching tests exist (e.g. TC-000139, TC-000029, TC-000050; 52 partial-approval cases) |
| CT-05 | Incomplete package | `MANIFEST.json` lists 3,114 files; 45 are absent (43 `coverage/*`, 2 `reports/*`) |
| CT-06 | Requirement catalogue incomplete | `requirements_scenarios/*.json` holds only BR-12B94100 and its 196 scenarios; the 1,020 DE/Ops cases reference BR/scenario IDs found only in the markdown traceability |
| CT-07 | Citations | **Improved:** 5,781 credit and 10 DE ATL105 quotes located verbatim on the cited page (0 mismatches). Ops: 10 of 892 quotes (7 cases) not locatable (RV-08) |

---

## 8. Regression against earlier defect reports

| Earlier finding | Topic | Status in 24-11 run |
|---|---|---|
| 20-11 F1 / V19-05 | GST claimed without tax segments | **Closed** (no such cases) |
| 20-11 F2 / D-11 | Table 001 claimed but absent | **Closed** (no table claim unrealised) |
| 20-11 F3 / V19-08 / D-16 | Follow-on keyed expiry MMYY | **Open** — DEF-05 (109 cases) + RV-02 (27); now an SME question |
| 20-11 F6 / D-22 | Extra faults in negatives | **Open** — 94 multi-fault negatives (DEF-06 … DEF-12) |
| 20-11 F7 / V19-03 / D-05 | Read entry with expiry-only data | **Fixed for positives**; open in 27 negative carriers (DEF-06) |
| 20-11 F9 | "Payment Tender Type forbidden" premise | **Closed** (no such cases) |
| 20-11 F12 / CD-04 | COF context tables / entry mode | **Fixed** — every COF original carries Tables 030/032/049/056 with entry 10 |
| 20-11 F13 / V19-06 / D-19 | Boundary with invalid Information Byte | **Open** — DEF-02 (6 IB cases + 6 others) |
| 20-11 F25 / D-21 | Oracle missing or too broad | **Partly** — flows still INFER `[0,2]`; issuer-outcome positives accept decline by design |
| 20-11 F32 | Host case without test data | **Open** — TC-001227 |
| 20-11 F34 / N17-14 | Inaccurate ATL105 references | **Fixed for credit/DE** (0 mismatches); ops fragments remain (RV-08) |
| N17-03 / D-04 | Authorization Only with Approval Number | **Fixed** — no original carries one; every follow-on runtime-links it |
| N17-04 | Preauthorized completion asserted invalid | **Fixed** — positive completions expect `0` |
| N17-05 / V19-07 | Seg 130 length miscomputed | **Open** in mutated carriers — DEF-08 |
| N17-06 / V19-04 / D-08 | Inapplicable card-program segments | **Fixed for positives**; open in 3 negatives (DEF-10) |
| N17-07 / V19-01 / D-17 | Partial approval expecting `0` | **Fixed** (`F` on partial legs) |
| N17-07 / D-16 | AVS response codes | **Fixed** (`3`/`4`) |
| N17-08 / D-13 | Offline PIN on non-chip entry | **Open** — DEF-15 |
| N17-08 / D-15 | CAT scenario labelled attended | **Fixed** for Prompt Code / Table 030; new inconsistency in 9F35 (DEF-13) |
| N17-11 / D-06 | Split-tender runtime binding | **Partly** — amount linked; 9F02 link missing in sidecar (DEF-16) |
| N17-13 / D-30 | Authorization Only reversal missing | **Closed** — covered by Authorization Only → Cancellation (TT `S`, p.85) |
| N17-13 / D-31, D-33, D-34 | Fallback 80, contactless-MSR terminal, entry 95/86 | **Open** — CT-03 |
| V19-02 | Table 030 missing on EMV | **Fixed** |
| V19-09 | MOTO Table 030 | **Partly** — originals fixed; COF follow-ons regress (DEF-14) |
| V19-10 | Table 048 3DS on card-present | **Closed** (no Table 048) |

---

## 9. What passed

These independent checks found **no defects** on any applicable leg and should be preserved in the next drop:

- Seg 100 and Seg 111 lengths, Number of Segments and Segment Type on every positive leg; Seg 130 length and EMV Chip Data Length on every positive EMV leg (289 credit EMV legs).
- Follow-on linkage on all 454 credit follow-on legs (apart from the expiry format in DEF-05 and Table 030 in DEF-14): Sequence Number, Terminal ID, PAN, entry mode (including 90 → 02), Approval Number present and runtime-linked, TOR amounts.
- No Approval Number or Local Date/Time on any original credit leg; no cash amount on any credit leg; no fuel fields outside petroleum contexts.
- Table 005 matches the scenario on every positive original; Table 030 on every EMV and COF original; Table 031 present and consistent per terminal; Prompt Code transaction type matches the leg role and the attended/CAT context.
- EMV 9F02 equals the Seg 100 amount and 9C matches the transaction type on every positive EMV leg; card sequence number equals 5F34.
- No sequence number reused by independent transactions on the same terminal.
- Partial-approval legs expect `F`; AVS cases expect `3`/`4`; totals arithmetic correct on all 40 generated (non-awaited) Totals legs.
- 5,781 credit ATL105 citations verified verbatim.

"No finding" is not certification: no host execution was performed, EMV cryptograms and PIN blocks were not validated, and client values remain outstanding (585 credit cases `needs_client_input`).

---

## 10. Recommended actions and exit criteria for the next drop

| Priority | Action | Closes |
|---|---|---|
| 1 | Boundary composer: always place the claimed value; validate it against the element domain and the MasterCard 7-digit limit; declare client-owned boundaries as awaited | DEF-01, DEF-02 |
| 2 | Negative composer: single-fault rule — mutate only the target sub-field; recompute every enclosing length from the bytes sent; keep the scenario's Table 005; build carriers from the scenario's valid positive (track data for reads, scenario card, no foreign segments, App. T-conformant EMV additional data) | DEF-06 … DEF-12, RV-04, RV-06 |
| 3 | Remove vacuous and false-premise negatives; generate TC-001227 data; realise trailing omissions; merge mid-segment "omitted" cases into "sent empty" | DEF-03, DEF-04, OBS-01 |
| 4 | Obtain BUYPASS confirmation and send YYMM on keyed/COF/fallback follow-ons (including scope for `C`/`U`) | DEF-05, RV-02 |
| 5 | Derive 9F35/9F33 and follow-on Table 030 from the original's context; write every declared runtime link (incl. 9F02) to the sidecar; prune infeasible decision-table rows | DEF-13 … DEF-16 |
| 6 | Fix verifier false rejects and inapplicable parameter checks; ship the 45 missing coverage/report files; add DE/Ops BRs to `requirements_scenarios`; correct `client_flow_coverage.csv` | TL-01 … TL-05, CT-04 … CT-06 |

**Exit criteria:** zero High defects; every negative carries exactly one fault (`NEG-MULTI-FAULT` = 0 on re-running `validate_run.py`); every boundary realised (`BD-NOT-REALISED` = 0); producer acceptance gates true or exclusions approved; Review items dispositioned by BA/SME; then client-value substitution and simulator execution.

---

## Appendix A — Reproducing the validation

```powershell
$env:PYTHONIOENCODING = 'utf-8'
$ev = 'C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\MC_Credit_24-11_Validation_Evidence'
python "$ev\validate_run.py" --root 'C:\Users\F5QGZOJ\Downloads\run_set_24_11_mastercard' `
  --spec 'C:\Users\F5QGZOJ\OneDrive - Fiserv Corp\Desktop\TestAISol\core-auth-ai-validation-framework\regression-artifact-validator\specifications\ATL105\docs\specs\extracted_text_new.txt'
python "$ev\build_register.py" --root 'C:\Users\F5QGZOJ\Downloads\run_set_24_11_mastercard'
```

Outputs: `findings.csv` (severities DEFECT / REVIEW / NEG = intended mutation of a negative / INFO), `case_disposition.csv` (FAIL / REVIEW / NO_FINDING per case), `defect_register.csv`, `defect_summary.json`, `summary.json`.
