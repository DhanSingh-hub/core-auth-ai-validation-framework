# ATL105 19-11: Detailed Validation and Defect Report

## 1. Decision

**DO NOT ACCEPT as a complete, specification-conformant, execution-ready delivery.**

There are genuine fixes compared with the supplied earlier reports. However, the current artifacts still contain **10 confirmed static defect families affecting 291 distinct test cases**, including **60 cases marked `ready`**.

This assessment covers every delivered case and test-data file with the implemented static checks. It is **not** a claim that every ATL105 rule, every optional table, every serialized byte, or every host outcome has been certified.

| Independent result | Count |
|---|---:|
| Cases parsed and indexed | 1,623 |
| Test-data files parsed and indexed | 2,010 |
| Confirmed defect families | 10 |
| Finding rows, one issue/case/affected file | 307 |
| Distinct cases with a confirmed defect | 291 |
| Producer-ready cases with a confirmed defect | 60 / 289 |
| Other cases, **not certified** | 1,332 |
| Remaining ready cases without a confirmed finding, **not certified** | 229 |
| Historical issue IDs dispositioned | 71 |
| Guide/spec coverage rows | 34 |
| Business-rule validation rows | 26 |
| Host transactions executed | 0 |

Finding counts overlap: a case can have more than one problem. Neither 307 finding rows nor the sum of issue-level case counts is the number of distinct failing cases. Historical IDs also overlap across the three supplied reports.

**Direct answer:** the cases/data are not all created correctly according to the specification. Structural assembly is good; several field, lifecycle, applicability, and oracle defects remain. Previous defects are **partly resolved, not fully resolved**.

## 2. Inputs, identity, and scope

### Current delivery

Input folder: `C:\Users\F5QGZOJ\Downloads\19-11`

Delivered:

- Business requirements JSON and Markdown.
- Business scenarios JSON.
- Test cases JSONL and Markdown.
- 2,010 request-data JSON files.

The current test-case JSONL, business-requirement JSON, business-scenario JSON, and **all 2,010 test-data files** are byte-for-byte identical to their corresponding primary/network artifacts in `Downloads\run_set_19-11`. The new folder is therefore a **reduced export of the same network corpus**, not evidence of a further regenerated network fix.

Test-case JSONL SHA256:

`293dc20a335cf08b0e07162302daeb1b2d3d70c4764358dc4b16f5aa91b59c7a`

Identity evidence: [input hashes](ATL105_19-11_Validation_Evidence/input_hashes.csv).

Build: `buypass-atl105-mastercard-credit-generated-42c2d5f6ba`  
Run: `20261119T163049432850Z`  
State: `CANDIDATE`; mapping: `candidate`; merchant provenance: placeholder.

**Not delivered in this folder:** Data Element Validation and Terminal & Host Operations sub-builds, standalone traceability reports, migration map, manifest, and producer acceptance/coverage reports. The earlier full package contains additional evidence, but it is not silently treated as a newly supplied or regenerated sub-delivery here.

### Source hierarchy

1. **Normative:** supplied BUYPASS ATL105 **2026-4** specification, October 09, 2026, 730 PDF pages.
2. **Explanatory:** attached [transaction-flow guide](ATL105_Transaction_Flows_Understanding_Guide.docx), based on **2025-3**. Its lifecycle/checklist guidance was used, with source-sensitive decisions checked against 2026-4.
3. **Regression baselines:** supplied Round5 D-01--D-37 report, consolidated CD-01--CD-20 log, and AI-team N17-01--N17-14 report.

Page references below are **1-based PDF page numbers in 2026-4**, not the guide's older PDF offsets. The guide is not treated as a newer normative specification.

Only Mastercard **Credit** applicability is evaluated here. Debit, EBT, stored value, standalone loyalty, check, fleet-card, and Visa-specific guide flows are not automatically missing Mastercard Credit requirements. Administrative messages require the absent operations delivery.

## 3. Method and boundaries

Performed:

1. Strict JSON/JSONL parsing, unique case IDs, requirement/scenario parents, all case-to-leg paths, orphan-file detection, and corpus hashes.
2. Catalog-wide reuse of the historical Round5 field/lifecycle checks, with current leg metadata preserved.
3. Independent adjudication against actual rendered data, negative-test target, placeholders, transaction role, runtime substitutions, and applicable source clauses.
4. Additional positive manual/fallback follow-on expiry checks and card-present Table 048 applicability checks.
5. Explicit reconciliation of all 71 historical IDs; removed tests and absent layers are not called fixed.
6. Independent guide-flow and business-rule matrices, not a reuse of producer coverage percentages.
7. Five executable evidence checks for count reconciliation, date findings, partial-oracle findings, placeholder exclusions, and runtime EMV-binding exclusions.

Historical checks produce **candidates**, not truth. In particular:

- `<AWAITING:...>` is not literal card data.
- An explicit runtime 9F02 binding is not a missing chip-amount binding.
- `INFER` with `acceptable_values` is not the same as no expected result.
- Required/conditional segment applicability is not established by a generic width check.
- An invalid request is not automatically a defective negative test; the issue is an unintended violation or an absent/wrong trigger.
- The source and rendered request schemas differ. Prompt Code splitting and repeated S111 table arrays were respected.

Not executed/certified:

- Host authorization, reversal matching, timeout recovery, terminal state, receipts, settlement reconciliation, cryptographic PIN/EMV validation, provisioned-token validity.
- Actual wire serializer and post-substitution encoded lengths.
- Every table/subtable's complete conditional semantics, every source quotation, or a full 730-page rule-by-rule implementation.
- Absent DE/operations packages or a Java framework run. The existing Java sample runner is a narrower/version-dependent aid, not used as a 2026-4 certification oracle.

## 4. Structural and artifact validation

| Check | Result |
|---|---|
| Case JSONL parses strictly | PASS: 1,623 records; no repair of malformed lines |
| Test-data JSON parses | PASS: 2,010 files |
| Unique case IDs | PASS |
| Scenario -> BR and case -> scenario parents | PASS: no unresolved parent IDs |
| Referenced distinct leg files | PASS: 2,010 |
| Missing/orphan data files | PASS: 0 / 0 |
| Current test-case Markdown IDs | PASS: all 1,623 case IDs represented |
| Financial request segment counts | No unintended count mismatch found |
| Message roots | 1,536 Financial; 390 EMV Financial; 84 Totals |
| Cases without request data | 145: 143 device cases and 2 blocked cases |
| Manifest/current migration/full trace reports | Not supplied; cannot validate or close those report-level issues |

The authoritative flow reference is the complete leg-file list, not only the first `test_data_file`. The independent [leg observations](ATL105_19-11_Validation_Evidence/leg_observations.csv) index all delivered files.

There are 31 `blocked_verification` cases with data still present. Shipping such files is not, alone, proof they are being executed; the execution scheduler must exclude them. No such scheduler run was supplied.

### Status and readiness

| Producer status | Cases |
|---|---:|
| ready | 289 |
| needs_client_input | 597 |
| requires_review | 487 |
| pending_sme | 217 |
| blocked_verification | 31 |
| blocked_no_test_data | 2 |
| **Total** | **1,623** |

Producer verification reports 1,449 PASS, 31 REJECTED_FINAL, and 143 NOT_APPLICABLE. These are producer metadata, not independent conformance results.

Only **17.8%** of cases are producer-ready. **60/289 (20.8%)** of that ready population fail at least one confirmed independent static check. The other 229 are **not certified executable**.

## 5. Confirmed defect register

All affected IDs, exact files, case line numbers, source clauses, statuses, and details are in [confirmed findings](ATL105_19-11_Validation_Evidence/confirmed_findings.csv).

| ID | Severity | Confirmed problem | Cases | Ready | Finding rows |
|---|---|---|---:|---:|---:|
| V19-01 | High | Partial approval first leg expects `0`, not `F` | 18 | 0 | 18 |
| V19-02 | High | Mandatory Table 030 absent on original/independent requests | 176 | 1 | 179 |
| V19-03 | High | Negative carriers contain unintended expiry-only E12 on read entry modes | 33 | 13 | 33 |
| V19-04 | High | Positive financial fixtures contain other-program segments | 16 | 14 | 16 |
| V19-05 | High | Declared GST / Track-1 condition absent from rendered data | 9 | 8 | 9 |
| V19-06 | High | Acceptance boundary approves invalid Information Byte `A` | 1 | 0 | 1 |
| V19-07 | High | EMV chip-length negatives also have incorrect S130 length | 2 | 2 | 2 |
| V19-08 | High | Listed manual/fallback credit follow-ons retain MMYY instead of YYMM | 35 | 19 | 39 |
| V19-09 | Medium | Positive MOTO/COF follow-ons change declared presentation context | 5 | 0 | 5 |
| V19-10 | Medium | Card-present positive tests send e-commerce-only 3DS Table 048 | 5 | 5 | 5 |

### V19-01 - Partial approval oracle remains incorrect

**Evidence:** TC-075668, TC-075768, TC-075879 and the remaining split-tender family. Each first leg is described as partially approved, but its leg expectation uses Response Code `0`.

**Expected:** E83 p.404 defines `F` for partial approval. The test must validate E6 Approved Amount, then derive the second tender's remainder. A final second-card approval does not replace the first leg's partial-approval assertion.

**Regression:** D-17 / N17-07 remain open. The old incorrect `2` has changed to another incorrect first-leg code, `0`.

**Fix/closure:** Assert `F` on the partial leg; bind and validate E6; execute several approved-amount/remainder values. Keep client-card blockers until supplied.

### V19-02 - Mandatory POS Condition Code table is missing

**Evidence:** TC-076439 and following Contactless Mobile Commerce cases omit S111 Table 030. The conservative confirmed population is 179 original/independent request legs across 176 cases.

**Expected:** Table 030 p.568 is required for EMV, internet-based/mobile commerce, and COF contexts. Setting an entry mode is not a substitute for sending the condition code.

**Important boundary:** Legacy checks also flagged follow-on-only requests. Those are excluded from this confirmed count rather than assuming every non-EMV follow-on with an inherited chip entry needs the same composition.

**Regression:** CD-03 remains open.

**Fix/closure:** Apply mandatory table selection after composing each original or independent leg; validate the value against its actual presentation/terminal profile.

### V19-03 - Negatives have an unrelated credential-format failure

**Evidence:** TC-077177 uses read entry `05` but a four-character expiry-only E12. TC-077178 has the analogous contactless carrier. This recurs in 33 negative cases, including 13 marked ready.

**Expected:** E12 pp.371-372 requires the appropriate read-card representation, not the keyed MMYY-only representation on these original read-entry requests. A negative targeting another element needs a valid credential carrier.

**Why it is a defect:** A decline cannot be attributed reliably to the named mutation when the request also has an unintended credential failure.

**Exclusions:** Awaited credential placeholders and legitimate truncated follow-ons are not treated as this defect.

**Fix/closure:** Generate negative carriers from a valid, profile-specific request and mutate only the intended condition; rerun all carrier checks.

### V19-04 - Incompatible segment composition still expects approval

**Evidence:** TC-075652 approves Payment Tender Type `AX` in Loyalty S108 on a Mastercard Credit financial request. TC-075655 similarly carries loyalty content. Other positive cases use incompatible fleet/program segments.

**Expected:** Apply the specific financial message layout and card-program conditions, not every segment encountered in the specification. Financial layouts pp.166-169/205-207 do not make a standalone loyalty layout a universal optional financial extension; fleet data has its own applicability.

**Regression:** D-08 / D-09 / N17-06 remain at least partly open. The same producer family also contains provisional negative controls for fields treated as approved in these positives.

**Fix/closure:** Remove invalid positive combinations or place them in the correct program/message family. Do not repair by changing only the case name or suppressing a warning.

### V19-05 - Objective is not implemented in the request

**Evidence:**

- Eight cases claim `Tax Type 1 = GST`, but send no corresponding tax field/segment. Example: TC-075654.
- TC-076186 claims `track = 1`, but sends manual entry `01` and expiry-only E12 `0730`, not a Track-1 request.

**Expected:** The generated payload and scenario must actually instantiate the parameter under test. Track-1 read semantics are described at pp.81/365/371.

**Regression:** D-12 / CD-16 / N17-01 are not closed.

**Fix/closure:** Test the claimed value in an applicable profile, or reject the combination as unsupported. A parameter in the title is not data coverage.

### V19-06 - Positive boundary has an invalid value

**Evidence:** TC-077218 states Information Byte exactly at maximum length is accepted, but sends `A`.

**Expected:** E44 p.386 permits the documented codes `?`, `0`, `1`; a one-character maximum does not make every one-character value valid.

**Regression:** D-24 persists in the network boundary population, even though the old misleading declined-name issue is fixed.

**Fix/closure:** Use a valid value at the width boundary; reserve `A` for the appropriate invalid-value/character negative.

### V19-07 - Negative S130 length is not recomputed

**Evidence:** TC-077186 and TC-077210 target EMV Chip Data Length. Their S130 segment length is also wrong. For TC-077186, the declared S130 length is `0054` while the retained encoded-content calculation is 201 bytes.

**Expected:** The enclosing segment length must account for the actual carrier after mutation. E84 and S130 layout rules govern the outer length independently of E189.

**Regression:** D-22 / N17-05 remain open.

**Fix/closure:** Preserve the intended E189 violation while recomputing unrelated framing; prove the negative has only the intended failure.

### V19-08 - Newly confirmed manual/fallback follow-on expiry regression

**Evidence:**

| Case | Original keyed MMYY | Actual follow-on | Required equivalent YYMM |
|---|---|---|---|
| TC-076187, reversal | 0131 | 0131 | 3101 |
| TC-076188, TOR | 0428 | 0428 | 2804 |
| TC-076192, reversal | 0130 | 0130 | 3001 |
| TC-076193, TOR | 0232 | 0232 | 3202 |

**Expected:** E12 p.372 defines original manually entered expiry as MMYY. Section 10.1.8.2 pp.94-95 specifies YYMM for its listed credit follow-ons. Change the representation without changing the date.

**Scope:** 39 affected follow-on files in 35 positive cases, 19 producer-ready. This confirmed count is deliberately limited to original manual/fallback modes `01`/`79` and the listed follow-on families.

**Exclusions:** COF-specific original format and void-of-return are not blanket-converted by this check.

**Important historical correction:** The consolidated log's corrected RV-01 is valid: a *different but equivalent* MMYY -> YYMM representation is not a defect. The present defect is the opposite: the generator copies MMYY unchanged into a YYMM-required follow-on. Do **not** undo the earlier correction.

**Fix/closure:** Normalize expiry internally as a date and render by transaction role; test multiple months, retry consistency, and each listed follow-on family.

### V19-09 - Follow-on presentation conflicts with the MOTO scenario

**Evidence:** TC-076573 starts a COF Mail/Phone Purchase with Table 030 `0102100004`, then sends TOR with `0100100004`. Four more positive MOTO/COF follow-on cases have this context inconsistency.

**Expected:** Compose the follow-on from the actual original channel and declared context, not a generic COF default that turns MOTO presentation into customer-present COF.

**Fix/closure:** Carry the correct scenario/profile context into follow-on table construction; validate against the case's own declared acceptance profile.

### V19-10 - A table is now present, but not applicable

**Evidence:** TC-075618, TC-075719, TC-075819, TC-076040, TC-076239 send Table 048 on card-present entries `05`, `07`, `90`, `91`, `79`. All five are ready.

**Expected:** Table 048 pp.586-587 is for Mastercard e-commerce 3DS authentication. Presence and length validation do not make it an applicable card-present condition.

**Regression interpretation:** The old absent-table defect is improved, but materializing a previously absent table can reveal a scope defect. This is a newly confirmed manifestation, not proof that every old table defect is closed.

**Fix/closure:** Restrict the scenario to an eligible e-commerce authentication profile, or remove it from this card-present grid.

## 6. Previous-run regression decisions

The complete [71-row regression matrix](ATL105_19-11_Validation_Evidence/previous_defect_regression.csv) includes a separate row for every D-01--D-37, CD-01--CD-20, and N17-01--N17-14 ID.

Meaning of closure states:

- **Fixed in retained population:** the concrete checked symptom is absent in applicable delivered fixtures; not host certification or proof of a generator code fix.
- **Partially fixed:** some components improved but another component or population remains open.
- **Design corrected; execution unverified:** the missing binding/contract is now expressed; actual runtime behavior has not been demonstrated.
- **Removed/not demonstrated:** the old case disappeared without replacement coverage. This is not a behavioral fix.
- **Not delivered:** no current evidence for the affected layer.
- **Corrected/withdrawn baseline:** an old assertion was wrong or overbroad.

### Important fixes verified

| Earlier issue | Current evidence | Closure boundary |
|---|---|---|
| Literal `PIN` / `16` | No unintended literal-format failure; named online-PIN cases await input | Actual keys, encryption and card execution not verified |
| Original authorization carries its own approval | No unintended carryover found with leg-aware checks | Host execution still absent |
| Named table absent | 342 table-sending claims; no missing-table candidate | Applicability still fails in V19-10 |
| AVS request/oracle | Awaited request data present; 29 AVS-related cases use corrected `3`/`4` | All avs=true cases client-blocked |
| Valid completion called invalid | 13 positive `3 -> 0` / `5 -> 4` chains; 7 ready | Full capture state not executed |
| Split card-B chip amount | All 6 EMV split cases explicitly bind 9F02 at runtime | Serializer/remainder execution not demonstrated |
| S102 concrete lengths | No concrete S102 length failure | 10 runtime product legs still need replay |
| Totals label/count | 64 present labels are `CC  `; present category counts are `00001`; 20 categories omitted | Totals economic meaning is not proved |
| Follow-on file references | All 2,010 distinct files resolve | Current standalone trace reports/migration absent |
| Issuer decline trigger | All 122 issuer-decline cases carry awaited data | None ready; no actual issuer decline executed |

### Round5 dispositions, compact view

| IDs | Current disposition |
|---|---|
| D-01,02,04,10,11,16 | Concrete checked symptom fixed in retained population |
| D-03 | PIN input design improved; execution/client dependencies remain |
| D-05 | Open: V19-03 |
| D-06,07 | Runtime binding improved; actual serialization unverified |
| D-08,09 | Open/partial: incompatible and synthetic optional content remains |
| D-12 | Open: V19-05 |
| D-13 | Retained non-chip offline-PIN combinations restricted away |
| D-14 | Issuer-trigger design improved; global semantic-negative closure not established |
| D-15 | Old CAT pairwise symptom not reproduced; deferred contexts not proved covered |
| D-17 | Open: V19-01 |
| D-18 | Old DL claims removed; operations replacement not delivered |
| D-19 | Name/code mismatch fixed; invalid boundary values still exist |
| D-20 | No nonfuel PIPS references detected; timing/resend oracles not globally revalidated |
| D-21 | Acceptable-code sets now supplied in ready INFER cases; still need rule-specific approval |
| D-22 | Open: unintended credential/framing violations |
| D-23,24 | Partial/open; wider DE population absent |
| D-25,26,27 | Not delivered |
| D-28 | Totals version review remains; operations not delivered |
| D-29 | Multi-blocker/status semantics need review, not automatic defect counting |
| D-30,31,33,34 | Coverage gaps remain |
| D-32 | Removed/not demonstrated: expired-card behavior |
| D-35 | Positive completion restored; no executable conformance certificate |
| D-36 | Old Table073 fabrication assertion corrected; other provenance review remains |
| D-37 | Case-level leg references fixed; report-level closure cannot be checked here |

### Baseline corrections that must not become new false defects

1. **Table 073 is real.** Current 2026-4 p.628 defines Future Transaction Amount. The old D-36 statement that this title is invented is not valid. A compact “Table 073 ...” citation is not necessarily a verbatim source quotation, but the table itself exists.
2. **Segment 153 length exists.** The field is `SegmentLengthIndicator`, not `SegmentLength`. No missing-length defect is recorded.
3. **Ready INFER is not no oracle.** All 66 ready INFER cases specify `acceptable_values: ["0","2"]`. The remaining concern is transaction-specific strength/approval, not absent values.
4. **Runtime chip amounts are now bound.** The six old-style S130-9F02 flags are not promoted to confirmed defects because explicit step-2 substitutions now exist.
5. **Optional response absence is not financial decline.** TC-075932/TC-075933 explicitly assert absence of response tables when acceptance flags are absent. They are not confirmed negative/approval contradictions.
6. **MC credit cashback must not be re-added as a positive fix.** The earlier recommendation was withdrawn; p.160 does not support Mastercard Credit cashback.
7. Proprietary-load segment count `1` is not universally required to be zero-padded `01`; that historical claim remains withdrawn.

## 7. Business-requirement validation

The supplied BR is a product-selection aggregate, not a set of independently approved atomic business rules. It contains 36 base scenarios plus 160 context scenarios, totaling 196. Its 576 supporting rules plus 14 response-check rules total 590; 354 supporting rules are marked requiring review.

Parent links are sound, but a valid parent link is not proof of semantic correctness. The declared mapping is still candidate.

The independent [26-row BR validation matrix](ATL105_19-11_Validation_Evidence/br_validation.csv) separates:

- Structural passing checks.
- Failing credential, partial-approval, mandatory-table, segment-applicability, negative-design, and profile rules.
- Restored completion/AVS designs.
- Client-blocked PIN/issuer/AVS inputs.
- Unexecuted serializer, EMV, TOR-state, totals and token requirements.
- Missing coverage and absent deliverables.

**BR verdict:** structure passes; applicability, completeness, approval and execution evidence do not pass.

## 8. Coverage against the attached guide and current spec

**100/196 scenarios have cases (51.0%); 96 have none.** Deferred contexts include supermarket/utilities attended and several unattended industry grids. Explicit deferral is better than fabricated coverage, but still incomplete coverage unless the scope is formally reduced.

The [independent lifecycle matrix](ATL105_19-11_Validation_Evidence/guide_lifecycle_coverage.csv) maps guide flows to actual case chains, roles, entry values and rendered segments. Counts overlap; most rows select positive cases, while the issuer-decline row explicitly selects its negative outcome population.

| Guide/spec behavior | Selected cases | Producer-ready | Assessment |
|---|---:|---:|---|
| F03 Authorization -> completion | 13 | 7 | Restored; not fully executed |
| F04/F77 CAT/petroleum context | 102 positive | 0 | Client/SME gated |
| F05 Purchase -> reversal | 32 positive | 14 | Present; expiry regression affects relevant manual flows |
| F07 Return -> void | 17 positive | 4 | Present; profile-specific credential rules remain |
| F08 Auth cancellation | 25 positive | 8 | Present; not a substitute for testing auth-only reversal |
| F13 Partial approval / second tender | 18 positive | 0 | All first-leg partial oracles incorrect |
| F14 TOR | 56 positive | 23 | Static flows present; queue/timer/clear-on-valid-decline unexecuted |
| F15 Issuer decline | 122 | 0 | Awaiting client decline data |
| F85 EMV payload | 272 positive cases | 76 | No kernel/cryptographic certification |
| F87 S153 network-token fixtures | 26 positive cases | 22 | Provisioned token/entitlement/lifecycle not proved |
| F96-F102 Totals | 84 positive cases | 0 | No reconciliation execution |

Still not demonstrated:

- Authorization-only reversal `3/5 -> 8`: **0 chains**.
- Fallback to swipe `80`: **0 legs**; `79` occurs on 196 legs.
- Entry modes `95` and `86`: **0 legs each**.
- Contactless-MSR-only terminal profile: **0 Table031=07 legs**; only `12` and `00` occur.
- Explicit expired-card objective and certification fixture: **0 named cases**.
- F13A/F90 account verification: **0 transmitted TT A observed**; confirm required scope with BA/SME rather than silently treating zero-value purchase as equivalent.
- DE/operations/download/CAPK/key-load behavior: **not delivered** here.

### Guide lifecycle requirements not established by request generation

- Capturing a prior authorization once, using the final actual amount and applicable local time.
- Reversing the approved portion after partial approval rather than the unapproved remainder.
- Preserving request/response references and prohibited-storage boundaries.
- TOR 30-second/no-valid-response trigger, same-device ordering, retry/route limits, and clearing on a valid decline as well as approval.
- Handling late original approval without turning an unresolved sale into an ordinary completed sale.
- Using an actual provisioned token, proper initial/subsequent COF initiator indicators, required network references, and entitlement-specific S153 echo.
- Accurate totals/settlement state rather than only syntactically valid buckets.

These are not all new payload defects; they are missing execution/acceptance evidence.

**Correction to the earlier structural report:** the producer's 229-row `flow_doc` crosswalk was not independently established to be a crosswalk of the user's attached guide. Its “0 generated” figure must not be reported as zero actual guide-flow coverage. This review uses the independent matrix above instead.

## 9. Review items and input blockers, not added to the 10 confirmed families

| Item | Evidence / next action |
|---|---|
| Runtime lengths | 18 split amount legs, 10 runtime product legs, 362 awaited-table cases in legacy checks; replay actual encoder after substitution |
| Placeholder/status semantics | 71 pending_sme cases have awaited data; 148 capability-gated cases lack awaited payloads. Multiple blockers/capability decisions can be legitimate; define primary and secondary blockers |
| Terminal capability | 78 chip-leg review flags across 54 cases use Table031 `00`; obtain actual certified terminal capability |
| Synthetic Totals versions | 84 Totals legs have version review candidates; supply real device/host values |
| Totals economics | 54 present card-type categories have zero amounts with count 1; determine intended auth/return/reversal/balance accounting from actual host state |
| EMV contactless | 185 contactless-leg review flags across 182 cases lack the historical check's contactless tag set; kernel/profile evidence required, not a blanket missing-tag defect |
| Appendix T framing / BCD prefix | Retained historical framing questions need certified vectors; not automatically counted as failures |
| Awaited credentials | Placeholders do not prove invalid track content or actual card/issuer behavior |
| Optional response tables | Merchant acceptance flags may be necessary but not sufficient; validate issuer/network/profile availability |
| Time-based/resend declines | Merchant timing obligations do not automatically imply a host decline code; validate oracle with source/SME |
| Ready INFER response sets | 66 ready cases allow `0`/`2`; approve transaction-specific outcomes rather than flagging all as no oracle |
| COF follow-on expiry | Wider COF-specific original format and retry identity require separate review; excluded from V19-08's conservative confirmed count |
| Completion local date/time | Applicable original preauthorization time must be established; blank examples need profile/source confirmation |
| Negative omission versus empty | TC-077176 is a candidate; logical JSON and declared length do not independently prove serializer field omission behavior |
| Provisioned network tokens | Synthetic layout-compatible token data is not evidence of a working provisioned token/account/expiry pair |

## 10. Required fixes and acceptance gates

### Generator / AI team

1. Correct all 10 confirmed families and regenerate the full affected population, not only the listed examples.
2. Enforce applicability **before** cartesian expansion: program, message direction, entry mode, channel, CVM and conditional tables.
3. Keep negative carriers valid except for their intended mutation; recompute unrelated lengths after mutation.
4. Use role-aware credential serialization and a normalized expiry date, not copied format strings.
5. Assert each intermediate outcome, especially partial approval, not just the final flow outcome.
6. Rebuild traceability and hashes from final delivered artifacts; include every leg and actual blocker.

### Client / BA / SME

1. Provide merchant/terminal configuration, PIN keys/cards, issuer-decline cards, AVS inputs, partial-approval cards and provisioned-token profiles.
2. Approve or formally exclude deferred contexts and missing supported entry/flow behaviors.
3. Resolve the guide's tender-specific TOR amount ambiguity and applicable profile/framing conflicts.
4. Approve per-transaction response sets and distinguish design-ready from execution-ready.

### Independent retest acceptance

- No confirmed defect in a producer-ready case.
- All 10 families replay clean against regenerated data.
- Every previously defective behavior has a valid replacement or an approved exclusion; removed cases alone do not close defects.
- Runtime remainder values, 9F02, S100/S102/S111/S130 lengths and message framing stay consistent after substitution.
- Intermediate partial approval, completion, cancellation, TOR and settlement results are executed and reconciled.
- DE/operations layers are redelivered and their historical issues rechecked.
- No invented 100% trace/coverage claim based on the single product BR or a scenario-only link.

## 11. Evidence, reproduction, and verification

Primary evidence:

- [Confirmed findings, 307 rows](ATL105_19-11_Validation_Evidence/confirmed_findings.csv).
- [Case-by-case disposition, 1,623 rows](ATL105_19-11_Validation_Evidence/case_disposition.csv).
- [Historical regression matrix, 71 rows](ATL105_19-11_Validation_Evidence/previous_defect_regression.csv).
- [BR validation matrix, 26 rows](ATL105_19-11_Validation_Evidence/br_validation.csv).
- [Guide/spec lifecycle matrix, 34 rows](ATL105_19-11_Validation_Evidence/guide_lifecycle_coverage.csv).
- [Scenario coverage, 196 rows](ATL105_19-11_Validation_Evidence/scenario_coverage.csv).
- [Leg observations, 2,010 rows](ATL105_19-11_Validation_Evidence/leg_observations.csv).
- [Input hashes](ATL105_19-11_Validation_Evidence/input_hashes.csv).
- [Source hashes](ATL105_19-11_Validation_Evidence/source_hashes.csv).
- [Audit summary](ATL105_19-11_Validation_Evidence/audit_summary.json) and [adjudication summary](ATL105_19-11_Validation_Evidence/adjudication_summary.json).

The separate [legacy candidate CSV](ATL105_19-11_Validation_Evidence/legacy_candidates.csv) intentionally retains the historical classifier's original labels. **It is not the confirmed defect register.** Use it to inspect excluded/ambiguous/intentional findings, not to inflate defect counts.

Reproduce from the workspace root with Python and the existing historical scripts:

```powershell
python .\ATL105_19-11_Validation_Evidence\validate_delivery.py `
  --root 'C:\Users\F5QGZOJ\Downloads\19-11' `
  --previous 'C:\Users\F5QGZOJ\Downloads\run_set_19-11' `
  --historical-scripts '.\core-auth-ai-validation-framework\regression-artifact-validator\Result_MD_Folder\MasterCard_Credit_Validations\Round5_Evidence\scripts'
python .\ATL105_19-11_Validation_Evidence\adjudicate.py
python .\ATL105_19-11_Validation_Evidence\build_matrices.py
python .\ATL105_19-11_Validation_Evidence\verify_evidence.py
```

**Validation outcome:** all corpus scripts completed; all five evidence checks passed. Inputs were not modified. No package was uploaded, no host transaction was sent, and no secret/card credential is needed in this report.

**Final verdict:** meaningful fixes are present, but the delivery remains **incomplete and not execution-ready**. Use the confirmed-finding register for remediation and the regression matrix for controlled closure, not producer PASS/ready labels alone.
