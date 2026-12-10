# ATL105 19-11 Test Case and Test Data Defect Report

**Prepared:** 23 November 2026  
**Input export:** `C:\Users\F5QGZOJ\Downloads\19-11`  
**Normative baseline:** BUYPASS ATL105 2026-4  
**Audience:** Development, QA, Business Analysis, and SME reviewers  
**Disposition:** **Do not accept or rerun this export as a clean, execution-ready suite.**

## 1. Executive summary

The supplied export is structurally readable and its test-data references resolve, but static validation confirms **10 defect families affecting 291 distinct test cases**. The register contains **307 finding rows** because a case can have multiple affected files or more than one defect. **60 of the 289 cases marked `ready` have at least one confirmed defect.**

The confirmed defects are in the test-case oracle, request composition, transaction-specific data, field applicability, or negative-test design. They can cause a case to fail for the wrong reason, pass without testing its stated objective, or report a response inconsistent with the intended transaction. Correcting only titles, status labels, or expected outcomes will not fix a request-data defect.

The 19-11 files are a reduced export of the network corpus already assessed: the test-case JSONL SHA-256 is `293dc20a335cf08b0e07162302daeb1b2d3d70c4764358dc4b16f5aa91b59c7a`, and the evidence records matching inputs. This export therefore does **not** demonstrate that the previous issues were regenerated or fixed.

### Results at a glance

| Check | Result | Meaning |
|---|---:|---|
| Test cases parsed | 1,623 | Structural parsing passed |
| Test-data JSON files parsed | 2,010 | Structural parsing passed |
| Missing / orphan test-data files | 0 / 0 | All case references resolve; this is not field-level conformance |
| Confirmed defect families | 10 | See the register below |
| Distinct test cases with a confirmed defect | 291 | Counts overlap across defect families |
| Producer-ready cases with a confirmed defect | 60 / 289 | Do not execute these as valid positive/negative controls before correction |
| Other cases certified by this static review | 0 | “No confirmed finding” does not mean host- or specification-certified |
| Host transactions executed | 0 | Runtime behavior, issuer response, and actual wire serialization remain unverified |

**Important distinction:** 1,332 cases are not marked ready by the producer. Of the 289 marked ready, 60 have confirmed static defects and the remaining 229 are **not independently certified**. Producer status is not a pass from this review.

## 2. Scope and evidence

The supplied folder contains the business-requirement JSON/Markdown, business-scenario JSON, test-case JSONL/Markdown, and `test_data` directory. I checked the reportable issues against the actual test-case and test-data examples and reconciled them to the independent evidence package.

- [Confirmed findings register](ATL105_19-11_Validation_Evidence/confirmed_findings.csv) contains each finding’s test-case ID, source line, status, polarity, data-file path, explanation, and cited specification clause.
- [Input hash evidence](ATL105_19-11_Validation_Evidence/input_hashes.csv) records that the supplied files match the assessed network corpus.
- [Case disposition matrix](ATL105_19-11_Validation_Evidence/case_disposition.csv) provides case-level pass/fail disposition for the confirmed static checks.
- [Business-rule validation matrix](ATL105_19-11_Validation_Evidence/br_validation.csv) separates structural passes, failures, blockers, and unverified items.
- [Prior-defect regression matrix](ATL105_19-11_Validation_Evidence/previous_defect_regression.csv) maps earlier IDs to their current disposition.
- [Detailed validation report](ATL105_19-11_DETAILED_VALIDATION_AND_DEFECT_REPORT.md) contains the full method, source boundaries, coverage analysis, and historical adjudications.

### What passed—and what did not

The cases and data files parse; case-to-scenario and case-to-data references resolve; no missing or orphan data files were found. These are **packaging and structural checks only**. They do not prove that the rendered fields are correct, that a negative case has only its intended fault, that the serializer produces valid wire lengths, or that a host will return the expected response.

The assessment used ATL105 2026-4 as normative. The attached transaction-flow guide is based on 2025-3 and is explanatory, so version-sensitive decisions were checked against 2026-4. The assessment is static: no host authorization, reversal matching, timeout recovery, terminal-state behavior, cryptographic PIN/EMV, settlement reconciliation, or post-substitution wire serialization was executed.

## 3. Confirmed defect register

Severity is based on whether a case can test the wrong behavior or produce an unreliable result—not on the producer’s readiness label. All case IDs and exact affected file paths are in the linked findings register.

| ID | Severity | Defect family | Cases | Marked ready |
|---|---|---|---:|---:|
| V19-01 | High | Partial-approval response oracle is wrong | 18 | 0 |
| V19-02 | High | Mandatory Table 030 omitted | 176 | 1 |
| V19-03 | High | Negative cases have an unintended credential-format fault | 33 | 13 |
| V19-04 | High | Positive Mastercard Credit requests include incompatible program content | 16 | 14 |
| V19-05 | High | Test objective is not represented in the request data | 9 | 8 |
| V19-06 | High | Positive boundary case sends an invalid Information Byte | 1 | 0 |
| V19-07 | High | Negative EMV mutation leaves an unrelated S130 length error | 2 | 2 |
| V19-08 | High | Manual/fallback follow-on expiry is not converted to required format | 35 | 19 |
| V19-09 | Medium | MOTO/COF follow-on changes the declared presentation context | 5 | 0 |
| V19-10 | Medium | E-commerce 3DS Table 048 is sent in card-present cases | 5 | 5 |

### V19-01 — Partial approval expects the wrong response code

**Affected:** 18 positive split-tender cases; none marked ready.  
**Example:** TC-075668, first leg `test_data/TD-TC-075668.step1.purchase.json`.

The scenario describes a **partial approval**, but its first-leg expected response code is `0`. ATL105 2026-4 E83 defines `F` for partial approval (PDF p.404). The first leg must assert the partial-approval response and validate the approved amount (E6); the second tender must use the remainder of the actual approved amount.

**Why it matters:** A wrong first-leg oracle can reject a valid partial approval or misclassify the transaction. A successful second leg does not prove that the first leg was partially approved or that the remaining amount was calculated correctly.

**Required correction and revalidation**

1. Change the partial-approval leg’s oracle to the specified partial-approval code; do not change unrelated transaction semantics to make the test pass.
2. Assert the approved amount and derive the next tender’s amount from that runtime value.
3. Replay several approved-amount/remainder combinations and confirm the emitted values and lengths after substitution.
4. Keep any cases needing client/SME inputs blocked until those inputs are supplied.

### V19-02 — Required POS Condition Code table is missing

**Affected:** 176 cases, 179 original/independent request legs; one case marked ready.  
**Example:** TC-076439, `test_data/TD-TC-076439.json`.

This mobile-commerce request uses entry mode `82`, but its Variable Information Data Segment contains only indicators `005` and `031`; Table 030 is absent. ATL105 Appendix I (PDF p.568) requires Table 030 for the applicable EMV, mobile/internet, and COF contexts. Entry-mode selection alone does not supply the missing table.

**Why it matters:** A request intended as a positive case can be rejected as incomplete before the feature named by the case is exercised. A blanket “table present” check is not sufficient either: table values must match the actual channel and terminal profile.

**Required correction and revalidation**

1. In the generator, determine Table 030 applicability for each original or independent request from its actual scenario/profile.
2. Add the required table with a BA/SME-approved value for the stated context.
3. Add a profile-aware check that fails a positive fixture when the table is missing and fails a fixture when the table conflicts with its declared channel.
4. Keep the negative case that deliberately omits Table 030 separate; confirm it has no unrelated faults.

### V19-03 — Negative cases contain an unintended credential-format error

**Affected:** 33 negative cases, including 13 marked ready.  
**Examples:** TC-077177 and TC-077178, `test_data/TD-TC-077177.json` and `test_data/TD-TC-077178.json`.

These requests target another negative condition, but use read-card entry contexts with a four-character expiry-only E12 (`0529`). For these original read-entry requests, the credential representation should match the read-card profile; the keyed/expiry-only representation is not a valid substitute. ATL105 E12 pp.371–372 describes the relevant representations.

**Why it matters:** The host may reject the credential before reaching the intended negative mutation. The result then cannot establish that the named rule was tested. This is a **multi-fault negative-test design defect**, not evidence that the intended negative rule is wrong.

**Required correction and revalidation**

1. Build each negative request from a valid credential carrier for its entry mode and profile.
2. Apply only the one intended invalid mutation.
3. Add a “single-fault” check that compares the negative fixture with its valid control and permits only the declared mutation.
4. Verify the expected failure is attributable to that mutation, not merely to any decline.

Do not treat awaited client credential placeholders as actual values or as proof of a credential defect.

### V19-04 — Positive Mastercard Credit requests include incompatible program content

**Affected:** 16 positive cases, 14 marked ready.  
**Examples:** TC-075652 and TC-075655.

The positive Mastercard Credit financial fixtures include loyalty or other card-program-specific content. For example, TC-075652 includes Payment Tender Type `AX` in Loyalty S108 while expecting approval. A field or segment being described somewhere in ATL105 does not make it universally applicable to every Mastercard Credit financial request; the financial message layout and program conditions control.

**Why it matters:** An approval expectation is paired with an unsupported or mismatched request composition. This may produce a legitimate rejection, and it can make a negative-control case contradict the positive case.

**Required correction and revalidation**

1. Remove inapplicable content from Mastercard Credit positives, or move the test into the correct product/program/message family.
2. Have BA/SME confirm applicability before converting a conditional rule into a universal Mastercard Credit rule.
3. Compare positive and negative controls after normalization so they differ in the intended business condition, not in unrelated program content.

### V19-05 — The stated test objective is not present in the request

**Affected:** 9 cases, 8 marked ready.  
**Examples:** TC-075654 and TC-076186.

- TC-075654 claims to test `Tax Type 1 = GST`, but its rendered request has no corresponding tax field/segment.
- TC-076186 claims `track = 1`, but the request uses manual/keyed entry `01` with expiry-only E12 `0730`, not a Track-1 request.

**Why it matters:** A case title or business-rule label is not evidence that a parameter was sent. The test can pass while never exercising the requirement, creating false coverage.

**Required correction and revalidation**

1. For each case, map the stated objective to the exact rendered field/table and assert that it is present with the approved value.
2. If the combination is not supported for the selected profile, change the scenario/profile or remove the coverage claim; do not retain a misleading test title.
3. Add a generated-artifact check comparing each “with field/value” objective against the emitted request.

### V19-06 — A positive boundary case uses an invalid Information Byte

**Affected:** one case, not marked ready.  
**Example:** TC-077218, `test_data/TD-TC-077218.json`.

The case claims that a one-character Information Byte at the documented maximum is accepted, but the data sends `A`. ATL105 E44 p.386 permits the documented codes `?`, `0`, and `1`; being within the one-character length boundary does not make `A` valid.

**Why it matters:** This is a value-domain error disguised as a length-boundary test. It can fail for the invalid value rather than test the maximum-length boundary.

**Required correction and revalidation**

1. Use a valid Information Byte at the maximum length for the positive boundary case.
2. Keep `A` only in a negative case whose objective is the invalid code/value.
3. Assert width and allowed-value membership independently.

### V19-07 — EMV negative mutation also breaks the enclosing S130 length

**Affected:** two negative cases; both marked ready.  
**Examples:** TC-077186 and TC-077210.

The cases target EMV Chip Data Length, but the enclosing S130 Segment Length is also incorrect. For TC-077186, the delivered evidence records declared S130 length `0054` while the retained encoded-content calculation is 201 bytes. The case therefore does not isolate the intended E189/EMV chip-length violation.

**Why it matters:** A rejection may be caused by malformed outer framing rather than the field under test. A test that violates two independent length rules cannot identify which rule the run actually validated.

**Required correction and revalidation**

1. Mutate only the EMV Chip Data Length for this test.
2. Recompute the enclosing segment length from the final payload, including any substitutions, using the serializer’s actual encoding rules.
3. Verify both the intended malformed field and the otherwise-valid outer framing in the generated wire representation.

### V19-08 — Manual/fallback follow-on expiry remains in the original format

**Affected:** 35 positive cases, 39 follow-on data files; 19 cases marked ready.  
**Examples:** TC-076187 and TC-076188.

The original keyed transaction uses expiry in MMYY, but the listed follow-on request copies that same representation where ATL105 2026-4 section 10.1.8.2 pp.94–95 requires YYMM. Examples:

| Case | Original MMYY | Follow-on currently sends | Equivalent YYMM required |
|---|---:|---:|---:|
| TC-076187, reversal | `0131` | `0131` | `3101` |
| TC-076188, time-out reversal | `0428` | `0428` | `2804` |
| TC-076192, reversal | `0130` | `0130` | `3001` |
| TC-076193, time-out reversal | `0232` | `0232` | `3202` |

The date itself should remain unchanged; only the representation changes for the applicable follow-on role.

**Why it matters:** Copy-through can make a valid original appear malformed in a follow-on and cause a false rejection. This is a transaction-role formatting regression, not a request to change the card’s expiry date.

**Required correction and revalidation**

1. Store/handle expiry as a date internally and format it according to the request’s transaction role.
2. Apply this conversion only to the listed manual/fallback follow-on families; do not blanket-convert COF originals or void-of-return cases, which have separate rules.
3. Test several month/year values, all listed follow-on families, and retries; confirm the same date is preserved and the emitted encoding is correct.

### V19-09 — MOTO/COF follow-on changes the declared presentation context

**Affected:** five positive cases; none marked ready.  
**Example:** TC-076573.

The original COF Mail/Phone Purchase uses a Table 030 value for its MOTO presentation. Its time-out reversal uses a different value that represents a customer-present COF context. The follow-on is therefore not carrying the presentation context declared by the scenario.

**Why it matters:** The request can be internally inconsistent across steps; a generic COF default may silently replace the original channel and invalidate the intended transaction-flow test.

**Required correction and revalidation**

1. Carry the original scenario’s presentation/channel context into follow-on construction where the applicable rule requires it.
2. Have BA/SME confirm the correct values for the MOTO and COF profile.
3. Add a cross-step assertion that compares declared scenario context with the original and follow-on request context.

### V19-10 — E-commerce 3DS Table 048 is sent in card-present cases

**Affected:** five positive cases; all five marked ready.  
**Examples:** TC-075618, TC-075719, TC-075819, TC-076040, and TC-076239.

These card-present cases use entry modes `05`, `07`, `90`, `91`, or `79` but send Table 048, which ATL105 Appendix I pp.586–587 defines for Mastercard e-commerce 3DS authentication. Having the table present and correctly sized does not make it applicable to the selected card-present profile.

**Why it matters:** A previously missing table can be “fixed” by adding it everywhere, creating a new applicability error. The case may test an invalid combination rather than a valid positive card-present transaction.

**Required correction and revalidation**

1. Restrict Table 048 to an eligible e-commerce authentication scenario/profile, or remove it from this card-present grid.
2. Add both positive applicability and negative non-applicability checks keyed to the approved entry-mode/profile matrix.
3. Do not close the earlier missing-table issue solely because a table is now present; presence and applicability are separate assertions.

## 4. Prior-run recurrence and regression prevention

Several findings are repeats or partial repeats of prior findings, so they should be treated as generator/regression-suite gaps rather than one-off data cleanup:

| Current finding | Earlier issue relationship | Revalidation emphasis |
|---|---|---|
| V19-01 | Round5 D-17 / N17-07 remains open | Check every partial first leg, its response code, E6 amount, and second-tender remainder |
| V19-02 | Consolidated CD-03 remains open | Check table requirements per applicable context, not only table presence |
| V19-03 | Round5 D-05 / N17-05 remains open | Validate a sound carrier before applying a negative mutation |
| V19-04 | Round5 D-08/D-09 / N17-06 remains open or partial | Validate program applicability and positive/negative contradictions |
| V19-05 | Round5 D-12 / CD-16 / N17-01 remains open | Assert objective-to-rendered-field consistency |
| V19-06 | Round5 D-24 remains open in the delivered network boundary case | Separate value-domain checks from width/boundary checks |
| V19-07 | Round5 D-22 / N17-05 remains open | Recompute enclosing lengths after every payload mutation |
| V19-08 | Newly confirmed regression | Add role-aware expiry formatting tests; do not undo the prior correction that equivalent MMYY/YYMM representations are not themselves a defect |
| V19-09 | N17-08 remains partially open | Preserve channel/CVM context across linked requests |
| V19-10 | Newly confirmed applicability manifestation | Prevent blanket table injection; validate applicable and inapplicable profiles |

The authoritative issue-by-issue history is the [prior-defect regression matrix](ATL105_19-11_Validation_Evidence/previous_defect_regression.csv). A finding marked fixed there means the checked symptom was absent from the retained population; it is not proof of a code fix or host certification.

### Required automation gates before generating the next run

1. **Objective-to-payload gate:** reject generated cases whose objective says “with X/value Y” unless the final request contains the correct applicable X/Y.
2. **Profile applicability gate:** validate both required and prohibited tables/segments against network, product, channel, entry mode, transaction type, and terminal profile.
3. **Single-fault negative gate:** compare each negative request with a valid control and ensure only the named condition is invalid.
4. **Transaction-role gate:** validate response oracles, approval references, amount/remainder behavior, expiry format, and channel context according to each leg’s role in the chain.
5. **Length/encoding gate:** recompute and validate nested and enclosing lengths after mutations and runtime substitutions using the actual serializer.
6. **Status gate:** do not label a case executable/ready while a confirmed static defect remains or required client/SME data is absent.
7. **Regression gate:** run all confirmed examples and prior retained controls after every generator or mapping change; report zero confirmed findings before promotion.

## 5. BA / SME decisions and coverage items (not counted as the 10 defects)

These items need an explicit scope or business decision. They should not be “fixed” by inventing data or by silently changing test objectives:

- **Scenario coverage:** only 100 of 196 scenarios have test cases; 96 are deferred. BA/SME should approve the in-scope contexts or formally document a reduced scope. Deferral is visible, but it is not complete coverage.
- **Program/table applicability:** approve the Mastercard Credit, loyalty, fleet, COF, MOTO, and e-commerce profile matrix used by the generator.
- **Required values and client inputs:** confirm terminal, credential, issuer/decline, AVS, and profile-dependent inputs. An awaited placeholder is not executable evidence.
- **Boundary behavior:** approve the exact positive and negative values for Information Byte, EMV lengths, response codes, and other enumerations from ATL105 2026-4.
- **Follow-on semantics:** confirm which original/follow-on transaction families inherit or transform field representations and channel data.
- **Execution evidence:** require host/terminal results for reversal matching, time-out/queue behavior, EMV/PIN cryptography, and settlement/totals; static JSON review cannot certify these.

The mapping remains candidate, and the current export does not include the DE/operations sub-builds or standalone migration/traceability reports. Those limitations should remain explicit in the revalidation sign-off.

## 6. Revalidation plan and exit criteria

### Development

1. Fix the data-generation rules behind each applicable family; avoid hand-editing only the representative case.
2. Regenerate all affected cases and data files from the corrected source.
3. Keep each negative case to its declared single fault and each positive case to an approved profile.
4. Produce a machine-readable change list mapping old case/file IDs to regenerated case/file IDs.

### Business Analysis / SME

1. Approve scenario scope and the 96 deferred scenarios’ disposition.
2. Confirm program, channel, terminal, and table applicability decisions.
3. Approve each case’s stated objective and expected behavior against ATL105 2026-4.
4. Supply or formally waive required client inputs; do not relabel blocked cases as ready.

### QA revalidation exit criteria

- All supplied JSON/JSONL parses and all case-to-data references resolve.
- **Zero** of V19-01 through V19-10 remain in the full regenerated population; validate the full population, not just the listed examples.
- All positive objectives are represented in the final payload; all negative cases have only the intended violation.
- Required/forbidden table checks pass for approved profiles.
- Response expectations, transaction roles, runtime amount substitutions, and encoded lengths pass.
- No confirmed defect remains in a case marked ready.
- Scenario coverage and all exclusions are approved and reported separately from defects.
- Host/terminal execution is completed for behaviors that cannot be certified statically, with actual outcomes attached to the run evidence.

**Release recommendation:** Hold the current export. Revalidate only after fixes are regenerated and the above exit criteria are met. Do not interpret a clean parse, resolved file references, or a producer `ready` status as a clean conformance run.
