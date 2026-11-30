# ATL105 Test Data and Test Case Validation: run_set_24_nov (Mastercard Credit)

| Item | Value |
|---|---|
| Test data | `C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Downloads\run_set_24_nov\test_data` (1,522 request JSON files) |
| Test cases | `C:\Users\F5H46GZ\OneDrive - Fiserv Corp\Downloads\run_set_24_nov\test_cases` (`test_cases.jsonl`, 973 TCs) |
| Build / run | `mastercard-credit-generated-491d46d2cd` / `20261124T160611536045Z` (built 2026-11-24T16:06:14Z, state `CANDIDATE`) |
| Scope | BUYPASS · ATL105 · MASTERCARD · CREDIT; producer spec version **2026-4** |
| Specification used | *BUYPASS Platform ATL105 Message Format Specifications* **2026-4** (`regression-artifact-validator/specifications/ATL105/docs/specs`); Chapters 10-13 and Appendices E, G, I, J, R, T |
| Framework | `regression-artifact-validator` → `TestDataSpecFieldValidationRunner` (field-by-field Ch. 11/12/13 + App. R/T/I/J/G oracles + TC↔TD fidelity), followed by context-aware adjudication of each finding against the 2026-4 text |
| Review date | 2026-11-25 |
| Nature | Static (paper) validation only. No message was sent to a host; nothing here certifies execution results. |

## 1. Bottom line

- **Package integrity passes.** All 973 TCs resolve to their test-data files (1522 referenced, 1522 on disk, 0 missing, 0 orphans). Every file has a sidecar, and every multi-leg TC has one file per step.
- **Most of the test data meets ATL105 2026-4.** The framework runner raised a FAIL on all 973 TCs. Checked against the spec, 1,913 of its 2,165 FAIL findings (88%) are validator false positives (Section 7). Most come from rules that ignore entry mode and from an Appendix T layout mismatch.
- **46 TCs have confirmed test-data defects** (Section 3). Most are client stand-in values that do not follow their element's layout, which the producer's own delivery contract forbids. The rest are a Product Code segment defect and an expiry-format switch on follow-on legs.
- **17 negative or boundary TCs have test-design defects** (Section 4). Three negative TCs exercise no violation at all, one uses a segment the EMV request does not allow, and the rest break more than one rule.
- **Coverage gaps against the spec** (Section 5). No TC sends the ATL105 fallback entry mode `80` (chip card swiped, §10.14.4). All 97 `EMV_FALLBACK` TCs use `79` (fallback to manual). Entry modes `86` and `95` are also absent.
- **122 TCs need SME or client confirmation only** (Section 6). Most are Contactless Mobile (`82`) requests sent without Segment 130.
- **Execution readiness:** 585 TCs are `needs_client_input`, 236 `requires_review`, 149 `pending_sme`, 2 `blocked_verification` and 1 `ready`. The data is structurally sound, but most of it cannot run until client values (PAN/track, PIN block, AVS, terminal) are supplied.

### Final verdict per test case (after adjudication)

| Verdict | TCs | Meaning |
|---|---|---|
| PASS (spec-conformant) | 788 | No confirmed deviation. Any runner FAIL was disproved against the 2026-4 text. Placeholder or client values remain as documented. |
| REVIEW | 122 | Not decidable from the spec alone. Needs SME or client input. |
| TEST-DESIGN DEFECT | 17 | Negative or boundary TC that does not isolate, or does not exercise, its stated violation. |
| DEFECT | 46 | Test data violates ATL105 2026-4 (or the delivery contract) outside any intended negative target. |
| **Total** | **973** | |

### By entry mode

| Entry mode (TC) | TCs | PASS | REVIEW | Test-design defect | Defect |
|---|---|---|---|---|---|
| EMV_CONTACT | 148 | 132 | 3 | 8 | 5 |
| MANUAL | 137 | 116 | 4 | 3 | 14 |
| EMV_CONTACTLESS | 136 | 126 | 2 | 3 | 5 |
| MAGSTRIPE | 126 | 118 | 2 | 2 | 4 |
| CONTACTLESS_MAGSTRIPE | 113 | 107 | 2 | 0 | 4 |
| CONTACTLESS_MOBILE | 109 | 0 | 105 | 0 | 4 |
| CREDENTIAL_ON_FILE | 107 | 99 | 2 | 0 | 6 |
| EMV_FALLBACK | 97 | 90 | 2 | 1 | 4 |

## 2. Package integrity and TC ↔ TD alignment

| Check | Result | Evidence |
|---|---|---|
| TC count vs `DELIVERY_CONTRACT.md` | PASS | 973 TCs parsed. All lines are valid JSON and IDs are unique. |
| Every `test_data_file` / `test_data_leg_files` reference resolves | PASS | 1522 distinct references, 0 missing |
| Orphan TD files (not referenced by any TC) | PASS | 0 of 1522 |
| Leg-file count = step count (multi-leg flows) | PASS | 443 flow TCs, 0 mismatches |
| One sidecar `test_data_meta/<file>.meta.json` per TD | PASS | 0 missing |
| `NumberofSegments` (E63) = segments present | PASS | 0 mismatches outside negatives. TC-000948 leaves E63 empty (collateral; see §4). |
| Message family vs Segment 130 | PASS | EMV requests carry 130 and non-EMV requests do not. The only exception is TC-000958, a deliberate negative. |
| TD values = TC inline `request` values | PASS (documented) | The runner flagged 552 differences. 546 are stand-ins the TC leaves null and the sidecar lists as `awaiting_client_value`, as the contract allows. The other 6 are deliberate violations in negative TCs. No undocumented divergence. |
| TC entry mode (dimension) = TD Table 005 PAN entry mode | PASS | Every mismatch is a deliberate negative (TC-000606…611: MOTO with an unsupported entry mode; TC-000960…962: corrupted Table 005). |
| Follow-on entry mode (App. J fn 1) | PASS | Follow-ons keep the original mode. Originals sent with `90` are followed by `02`, which App. J allows. No reversal keeps `90`. |
| Producer flow carry links | PASS | `coverage_report.json`: 0 broken; follow-on legs 34/34 exercised |

## 3. Confirmed test-data defects

Each row was checked against the 2026-4 text. `DELIVERY_CONTRACT.md` requires client-awaiting fields to carry "a provisional value of the element's own layout". D-01 to D-03 are stand-ins that break that rule, so those messages are not valid ATL105 until the client replaces them. D-04 and D-05 are generator composition defects.

| ID | Defect | TCs | TD value(s) | ATL105 2026-4 requirement | Fix |
|---|---|---|---|---|---|
| D-01 | Table 003 (AVS) stand-in is 1 character | 21: TC-000052, TC-000053, TC-000106, TC-000107, TC-000156, TC-000201, TC-000246, TC-000247, TC-000298, TC-000299, TC-000344, TC-000389, TC-000597, TC-000598, TC-000599, TC-000600, TC-000601, TC-000602, TC-000603, TC-000604, TC-000605 | `N`, `X`, `G`, `V` (length `001`) | App. I-5 *AVS Information*: the first 9 characters are always a ZIP (5 + 4 spaces) or ZIP+4, followed by 0-20 street characters (max 29). | Use a layout-valid stand-in, e.g. `30301    123 MAIN ST`. Recompute the Seg 111 length. |
| D-02 | Table 006 (Currency Code) stand-in is 1 character | 8: TC-000003, TC-000056, TC-000112, TC-000160, TC-000204, TC-000250, TC-000304, TC-000349 | `F`, `2`, `U`, `Y` (length `001`) | App. I-5 *Currency Code Information*: Table Data n, fixed length 3 (default `840`). | Send `840` (or the TC's currency) with length `003`. |
| D-03 | Table 004 (Card Verification) value is alphabetic | 2: TC-000345, TC-000346 | `R` | App. I-5 *Card Verification Information*: Table Data n; MasterCard 3 bytes. | Use a 3-digit CVC2 stand-in, or omit it where stored-credential rules forbid CVV. |
| D-04 | Product Code Data Segment 102 on follow-on legs: Unit Price `750` is invalid | 10: TC-000860, TC-000861, TC-000871, TC-000872, TC-000886, TC-000887, TC-000895, TC-000896, TC-000904, TC-000905 (step-2 cancellation / split-tender legs, Petroleum CAT) | step 2 Unit Price `750` (step 1 correctly uses `21500`) | E107 (p.13-81): the leading digit is the number of assumed decimals (max 3), so `750` means 7 decimals and is invalid. Product Amount `750` correctly equals the step-2 Nonfuel Amount. | Use Unit Price `2750` (= 7.50) and recompute the Seg 102 length. |
| D-05 | Follow-on leg changes the expiry format from MMYY to YYMM | 5: TC-000523, TC-000542, TC-000562, TC-000595, TC-000625 (Auth Only → Purchase issuer-decline flows; manual / fallback-to-manual) | step 1 / step 2: `0530 / 3005`, `0331 / 3103`, `0832 / 3208`, `0432 / 3204`, `1232 / 3212` | E12 (p.13-31/32): manually entered expiry is MMYY, and a follow-on must send the expiry of the original credentials. `3005` read as MMYY has month 30. | Carry the step-1 E12 value unchanged into the follow-on. |

## 4. Test-design defects (negative and boundary TCs)

The set has 271 negative-polarity and 3 boundary TCs. The runner's FAILs on the targeted element are expected and are excluded as `INTENDED_NEGATIVE` (45 findings on 21 TCs). The problems below are in the test design itself.

### 4.1 Negative TCs that exercise no violation

| TC | Entry mode | Stated violation | Why the premise fails (2026-4) |
|---|---|---|---|
| TC-000950 | EMV_CONTACT | NFC Payment Tokenization Data Segment (123) omitted 'where p.688 requires it' | Seg 123 is required only on transactions involving tokenized data (p.11-43). The TC uses a real PAN (515864…) with no token, and p.688 is the Appendix O glossary. The TD is a valid EMV request, so there is no violation to test. |
| TC-000963 | EMV_FALLBACK | EMV Request Data Segment (130) omitted 'where p.162 requires it' | p.162 (§10.14.4) defines fallback as magnetic-stripe processing of a chip card. A fallback request is a non-EMV Financial Transaction Request, so Segment 130 does not belong in it. The TD (Financial Transaction Request, T005=791) is valid. |
| TC-000972 | MAGSTRIPE | EMV Request Data Segment (130) omitted 'where p.142 requires it' | p.142 is §10.13 Payment Tokenization. A magstripe swipe (T005=901) is sent as a non-EMV Financial Transaction Request with no Segment 130. The TD is valid. |

These TCs expect a decline, but the TD is a valid message. Either delete them or retarget them: send the TD as an *EMV* Financial Transaction Request without Segment 130 (as TC-000958 does), or use a tokenized PAN for Segment 123.

### 4.2 Other negative-design issues

| TC(s) | Issue | Evidence |
|---|---|---|
| TC-000971 | Targets *Loyalty Track 2 Data* length, but puts a Loyalty Card Data Segment (108) in an **EMV** Financial Transaction Request, where the spec contradicts itself. The segment also has a blank Segment Type and a blank (Required) Loyalty Program ID. | **Spec conflict.** The Ch. 12 matrix (p.12-2) ticks 108 for the Financial Transaction Request, Loyalty Card Transaction Request and EMV Financial Transaction Request. The Ch. 11 layouts list no 108: neither §11.1 (Financial Transaction Request, Data Section 3, p.11-5/6) nor §11.8.1 (EMV request, Data Section 3, p.11-43/44). The only layout that carries 108 is §11.2 Loyalty Card Transaction Request (p.11-12, 108 = R). Ch. 12 defers to Ch. 11 for specific message contents, so 108 in an EMV request is **not supported by its message layout** and needs BUYPASS confirmation. Either way, the length test is not isolated. Move it to a §11.2 Loyalty Card Transaction Request. |
| TC-000950, 958, 963, 972 | `violated_element_name` = **Prompt Code** on missing-segment negatives. | The violated item is a segment (123 or 130), not E78. The label misroutes defect triage. |
| TC-000958 | Valid negative (EMV request without Seg 130) but cites **p.77**. | p.77 is §9.3 *Host Totals*. The requirement is on p.11-43 ("130 … R … the only segment required for all EMV financial transactions"). |

### 4.3 Negative or boundary TCs that break more than one rule

A `single_rule_broken` or boundary test must isolate one rule. In these 14 TCs the TD also violates other rules, so a host rejection cannot be attributed to the targeted rule.

| TC | Stated target | Additional violations in the TD |
|---|---|---|
| TC-000606 | Single rule broken: Mail/Phone Authorization Only with entry mode 05 (EMV Contact Chip, not supported) -> decl | EMV Request Data Segment (130) `absent` (SEG130-R-017/R-001) |
| TC-000607 | Single rule broken: Mail/Phone Authorization Only with entry mode 07 (EMV Contactless Chip, not supported) ->  | EMV Request Data Segment (130) `absent` (SEG130-R-017/R-001) |
| TC-000946 | Partial Approval Indicator: Required field Partial Approval Indicator omitted | SegmentLength (value) `071 (computed 68)` (E84-SEG100-LENGTH) |
| TC-000948 | required segment 100 Standard Message Data Segment omitted | NumberofSegments `` (E63-EMV-FINANCIAL-REQUEST-COUNT) |
| TC-000949 | EMV Chip Data Length: Required field EMV Chip Data Length sent empty | EMVChipData (Appendix R oracle) `-` (BR-SEG100-APPR-EMV-COMPANION); SegmentLength (value) `0054 (computed 201)` (SEG130-R-003/R-004) |
| TC-000951 | Product Amount: Product Amount contains a character outside its character type (N) | PromptCode.TransactionType `4` (APPG-TXN-TYPE) |
| TC-000952 | Prompt Code: Required field Prompt Code omitted | CardDiscretionaryBlockData.Expiry `1030` (TRACK2-EXPIRY-YYMM) |
| TC-000953 | Prompt Code: Required field Prompt Code sent empty | CardDiscretionaryBlockData.Expiry `0527` (TRACK2-EXPIRY-YYMM) |
| TC-000954 | Product Code: Product Code contains a character outside its character type (N) | NumberofProducts `` (SEG102-E62); ProductAmount `` (SEG102-E76); Quantity `` (SEG102-E81); SegmentType `` (E85-SEG102-TYPE); ServiceLevel `` (SEG102-E87); Sum of ProductAmount vs Segment 100 amounts `0 vs 1500` (SEG102-TOTAL); UnitPrice `` (SEG102-E107); UnitofMeasure `` (SEG102-E106) |
| TC-000960 | Variable Information: Variable Information one byte over its documented maximum length (982) | Section[1].POS Entry Mode (App. J) `AAAAAAAAAAAAAAAAAAAAAAAA` (APPJ-POS-ENTRY-MODE); Section[1].POS Entry Mode vs TC leg entry_code `AA` (LEG-ENTRY-MODE); SegmentLength (format) `1019` (E84-SEG111-LENGTH) |
| TC-000961 | Variable Information Indicator: Variable Information Indicator value not in its documented valid values | CardDiscretionaryBlockData.Expiry `0928` (TRACK2-EXPIRY-YYMM); Section[1].VariableInformation `000` (APPI-SELECTOR); Section[4].POS Entry Mode (App. J) `N` (APPJ-POS-ENTRY-MODE); Section[4].VariableInformation (Table 005) `N` (APPI-T005-R001) |
| TC-000962 | Variable Information Indicator: Variable Information Indicator one byte over its documented maximum length (3) | CardDiscretionaryBlockData.Expiry `0928` (TRACK2-EXPIRY-YYMM); Section[1].VariableInformation `000` (APPI-SELECTOR); Section[4].POS Entry Mode (App. J) `T` (APPJ-POS-ENTRY-MODE); Section[4].VariableInformation (Table 005) `T` (APPI-T005-R001) |
| TC-000970 | Prompt Code: Required field Prompt Code omitted | CardDiscretionaryBlockData.Expiry `1127` (TRACK2-EXPIRY-YYMM) |
| TC-000971 | Loyalty Track 2 Data: Loyalty Track 2 Data one byte over its documented maximum length (38) | Loyalty Card Data Segment `-` (11.8.1-SECTION3) |

## 5. Coverage gaps and semantic deviations against the spec

| ID | Gap | Evidence | Recommendation |
|---|---|---|---|
| G-01 | **ATL105 fallback is not tested.** All 97 `EMV_FALLBACK` TCs (named "Chip Fallback") send PAN entry mode `79` (*chip fallback to manual*) with an expiry-only E12. No TC sends `80`. | §10.14.4 (p.10-83/84): "Fallback is defined as the acceptance of chip cards via magnetic-stripe processing … The device is EMV enabled, the card is chip and the card is swiped → always send the Fallback Entry Mode of '80'". The producer's `coverage_report.json` also lists entry modes `80, 86, 95` as missing. | Add fallback-to-swipe TCs (T005 `80x`, full Track 2 with a chip service code `2xx`/`6xx`, no Segment 130). Keep the `79` set, relabelled "fallback to manual". |
| G-02 | Entry modes `86` (dual-interface contactless to contact) and `95` (ICC, CVV unreliable) are not covered. | App. J valid PAN entry modes; `coverage_report.json` → `entry_mode.missing`. | Add them or record an SME exclusion. |
| G-03 | 96 of 196 scenarios have no TCs. | `coverage_report.json` `skips_by_reason` (skip records): unattended contexts are `deferred_pending_sme` (96), and petroleum/MCC 5542 unattended legs are not CAT-allowed under p.83 (19). | SME decision on the unattended contexts. |
| G-04 | No request rule has its own dedicated TC. | `coverage_report.json` `rules`: 576 linked request rules, 0 tested by their own TC (all are only referenced on happy paths). | Treat rule coverage as indirect. It is not evidence of per-rule negative coverage. |

## 6. Items needing SME or client confirmation

| ID | Item | TCs | Detail |
|---|---|---|---|
| R-01 | Contactless Mobile (`82`) sent as a non-EMV Financial Transaction Request without Segment 130 | 110 | App. J `82` = *contactless mobile commerce device*. Mastercard wallet taps are normally EMV contactless (`07` + Segment 130). Confirm whether `CONTACTLESS_MOBILE` means in-app/m-commerce (82, no chip data) or a wallet tap (07, EMV). The client template also flags these names as untraced. |
| R-02 | Totals leg after Authorization Only: AO bucket `1500`, Grand Total `0` | 10: TC-000438, TC-000460, TC-000484, TC-000503, TC-000522, TC-000541, TC-000561, TC-000580, TC-000594, TC-000624 | The TC name says "totals include it". Card Label `AO` is valid (E13). Confirm whether auth-only amounts roll into Grand Total. Device totals are awaiting client values. |
| R-03 | Encrypted PIN Block stand-ins are random AN36 | 7: TC-000040, TC-000078, TC-000151, TC-000196, TC-000241, TC-000291, TC-000384 | E33 is AN 36 (DUKPT KSN 16-20 + PIN block 16), so the length and character type pass. The values are not hex, so they will fail host HSM validation until the client supplies real blocks (`awaiting_client_value`). |
| R-04 | Balance Inquiry without Nonfuel Amount | TC-000973 (and the same pattern in all 27 BI TDs) | The validator expects >0. Confirm amount applicability for Balance Inquiry (type `E`). |
| R-05 | Placeholders | all | Merchant/terminal `JX41894821001` is a placeholder (`merchant_provenance=placeholder`). E102 must be BUYPASS-assigned. |

## 7. Validator false positives (for the framework owners)

The runner reported a FAIL on all 973 TCs. After adjudication, **1,913 findings on 865 TCs are false positives**. They should not be raised as AI-data defects. The runner also cites the 2026-3 release while this run is 2026-4.

| Runner rule | Findings | TCs | Why it is a false positive (2026-4 evidence) | Suggested runner fix |
|---|---|---|---|---|
| `SEG130-R-017/R-001` | 603 | 577 | Raised on every non-EMV, non-reversal leg regardless of entry mode (magstripe `90/02`, contactless MSR `91`, manual `01`, COF `10`, fallback `79`). Segment 130 belongs only to the EMV Financial Transaction Request (§12.20, p.11-43). | Require 130 only when the leg's Table 005 PAN mode is a chip read (05/07/95/86). |
| `TRACK2-EXPIRY-YYMM` | 501 | 336 | Assumes Track 2 `YYMM` for every E12. E12 (p.13-32): "For a card whose number has been manually entered, the expiration date is in MMYY format". Manual, COF and fallback-to-manual TDs correctly send MMYY (e.g. `0730`). | Select MMYY or YYMM from the PAN entry mode, and inherit it on follow-ons. |
| `BR-SEG100-APPT-TABLE-ID-MATCH` | 289 | 283 | App. T-1: EMV Table Data uses Table ID `001` (E191), length `006` (E192) and data `EMVYES`/`EMVNOT` (E118). The TD sends exactly that. The oracle wrongly expects the Table ID to be embedded in E118. | Parse E191/E192/E118 as separate fields for Seg 130. |
| `BR-SEG100-APPT-EMV-TABLE-DATA` | 289 | 283 | Same root cause as above: it reads `EMV` as the Table ID. | Same as above. |
| `TRACK2-SERVICE-CODE-CHIP` | 128 | 125 | Requires a chip service code (2xx/6xx) on magstripe and contactless-MSR swipes (`101` is valid for those card profiles). This is an ISO 7813 heuristic, not an ATL105 rule. | Apply only for chip-read modes (05/07) and fallback swipes (80). |
| `FOLLOW-ON-SAME-ENTRY` | 64 | 55 | App. J fn 1: follow-ons "use a PAN Entry Mode code 02 when referencing an original … in which a PAN Entry Mode code 90 was used". The `901 → 021` reversals are correct. | Add the 90→02 exception. |
| `SPLIT-TENDER-9F02` | 15 | 15 | Checks EMV Tag 9F02 on split-tender legs that are magstripe, MSR or manual and carry no chip data. | Skip when the leg has no Segment 130. |
| `SEG105-E13-VALUE` | 10 | 10 | E13 lists `AO` = *Authorization only* as a valid Card Label. The runner expects `CC` only. | Use the full E13 code list. |
| `SEG102-TOTAL` | 10 | 10 | Product Amount equals the Segment 100 Nonfuel Amount; the runner's sum failed only because it could not parse the invalid Unit Price (reported separately under SEG102-E107). | - |
| `SEG100-R-041` | 2 | 2 | TC-000138/183 are Track 1 reads. E12 says the data before the first `^` (`B` + PAN) goes in E2 and the rest in E12. | Add a Track 1 branch (E2 ANS). |
| `SEG100-R-042` | 2 | 2 | Same Track 1 case. | Same as above. |

## 8. Method and reproducibility

1. Built the framework (`mvn compile` in `regression-artifact-validator`, JDK 27).
2. Ran `com.coreauth.validator.canonical.TestDataSpecFieldValidationRunner <test_data> <test_cases.jsonl> <out> @ids.txt` over all 973 TC IDs. This gave 973 per-TC field reports with 2,165 FAIL findings outside TC↔TD fidelity, plus 552 TC↔TD fidelity flags.
3. Re-scored every FAIL with the leg's context (Table 005 PAN entry mode, message family, follow-on role, TC polarity and target, sidecar `valueSubstitutions`). Every re-scoring rule is tied to quoted 2026-4 text: E12, E13, E33, E107, App. I-5 (Tables 003/004/006), App. J and fn 1, App. T-1, §10.14.4 and §11 EMV Data Section 3.
4. Added package checks the runner does not perform: reference resolution, orphans, sidecars, leg/step parity, E63 segment count, family vs Seg 130, TC dimension vs Table 005, and the producer coverage report.

Adjudicated finding totals:

| Classification | Findings | TCs |
|---|---|---|
| CONFIRMED | 46 | 46 |
| NEGATIVE_COLLATERAL | 30 | 14 |
| REVIEW | 131 | 126 |
| INTENDED_NEGATIVE | 45 | 21 |
| FALSE_POSITIVE | 1913 | 865 |

**Limits.** This review covers request messages only; responses and host behaviour are not executed. EMV cryptograms, PIN blocks and client card data are placeholders and are not validated for content. Rules the runner marks REVIEW (for example App. I tables with no implemented predicate, such as 049 and 072) are not independently certified.
