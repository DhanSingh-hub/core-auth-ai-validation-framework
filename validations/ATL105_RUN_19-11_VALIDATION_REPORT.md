# ATL105 AI Run Validation — 19 November 2026

**Assessment date:** 20 November 2026  
**Run:** `C:\Users\F5QGZOJ\Downloads\run_set_19-11`  
**Overall result: NOT ACCEPTED — candidate build; coverage and traceability gates fail.**

The primary/network corpus has since received a deeper field/lifecycle regression assessment in the [detailed 19-11 report](ATL105_19-11_DETAILED_VALIDATION_AND_DEFECT_REPORT.md). That report supersedes this report's network-conformance discussion and corrects the interpretation of the producer flow crosswalk below.

## Executive summary

The package is structurally well assembled: all JSON/JSONL artifacts parsed, the test-data references resolve, the rendered workbooks include all referenced data files, and the per-build manifest checksums matched. These checks do **not** establish full ATL105 conformance or execution readiness.

The primary Mastercard Credit build is explicitly `CANDIDATE`, and seven of its own acceptance checks are false. Only 100 of 196 scenarios have test cases; only 289 of 1,623 primary test cases are marked ready. Its traceability matrix reports 100% full-chain coverage while marking scenarios with no test case or test-data file `FULLY_TRACED`. The aggregate `TRACEABILITY.md` also reports 2,007 leg files while its detailed rows contain 3,066 distinct file paths.

**Recommendation:** do not accept this run as complete or execution-ready. Resolve the coverage, SME/review, and traceability issues below, then regenerate and revalidate.

## Scope and normative baseline

The run contains three builds:

| Layer | Scenarios | Test cases | Test-data files | Ready |
|---|---:|---:|---:|---:|
| Mastercard Credit | 196 | 1,623 | 2,010 | 289 |
| Data Element Validation | 35 | 1,030 | 1,014 | 739 |
| Terminal & Host Operations | 9 | 47 | 42 | 20 |
| **Total** | **240** | **2,700** | **3,066** | **1,048** |

The attached guide (`C:\Users\F5QGZOJ\Downloads\ATL105_Transaction_Flows_Understanding_Guide.docx`) declares its source baseline as ATL105 version **2025-3** (June 12, 2025) and describes itself as an explanatory companion, not a replacement for the specification. The run declares ATL105 **2026-4**. I used the matching specification (`C:\Users\F5QGZOJ\Downloads\BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4 (1).pdf`) as normative when checking the cited rules. It is dated October 9, 2026 and has 730 pages. The guide/spec version difference is a validation caveat, not by itself a run defect.

## Findings

### F1 — Primary build does not meet its own acceptance criteria — **High**

`build_manifest.json` marks the run `CANDIDATE`. In `coverage/coverage_summary.json`, these checks are false:

| Metric | Actual | Acceptance target | Result |
|---|---:|---:|---|
| Negative-test share | 25.8% | 40% | Fail |
| Composition gaps | 408 | Maximum 200 | Fail |
| Unclaimed rules | 95 | 0 | Fail |
| Response tables checked | 16 | At least 25 | Fail |
| Template parity by rule | 41.2% (70/170) | 60% | Fail |
| Themes with host coverage | 61% | 90% | Fail |
| Host cases verified PASS | 1,449/1,480 | All | Fail; 31 are `REJECTED_FINAL` |

The report's `coverage_gaps: 0` does not mean these acceptance criteria passed; the build summary independently records the gaps and failed metrics.

### F2 — Scenario coverage is incomplete; producer flow crosswalk remains unresolved — **High**

- Only **100/196 (51.0%)** Mastercard Credit scenarios have test cases. The other **96** are explicitly deferred pending SME decisions for unattended, supermarket, utilities, and hospitality contexts.
- `test_cases/client_flow_coverage.csv` contains **229** producer `flow_doc` crosswalk rows: **0 generated**, **112 `sme_question`**, **66 `not_generated`**, and **51 `separate_program`**. Its source was not independently established to be the user's attached guide. These flags therefore do not establish zero actual guide-flow coverage. Use the independent guide/lifecycle matrix in the later detailed report.
- These deferrals are visible in the artifacts, but they prevent a claim of complete scenario/flow coverage.

### F3 — Traceability artifacts overstate or misstate coverage — **High**

1. `reports/traceability_matrix.md` claims **100% full-chain coverage** and no gaps. However, its detailed rows include SME-deferred scenarios with no test-case ID and no test-data path, marked `FULLY_TRACED`. The corresponding full JSON has **96** such scenarios. Its own definition says `FULLY_TRACED` means concrete test data was resolved on disk. These rows should be scenario-only/deferred, not full-chain traced.
2. The aggregate `TRACEABILITY.md` summary reports **2,007 legs / 2,007 leg files**. Its detailed rows contain **3,066 distinct test-data paths**—2,010 primary, 1,014 data-element, and 42 operations files—all of which exist. The summary count therefore does not reconcile with the detailed index.
3. The aggregate `TRACEABILITY.md` and `SCENARIOS.md` are not listed in the root `MANIFEST.json` file-hash map. The layer-specific manifests do cover their own listed files, but the aggregate documents are not checksum-protected by that map.

### F4 — Many behavioral oracles remain provisional — **High / review required**

The primary build reports **128 test-case audit findings**: 2 high and 126 medium. Of the medium findings, **124** say the case has only generic checks and a `FLAG` response oracle; 2 concern the quoted test-case name. For example, the timeout-reversal and mismatched-original-reference cases are titled “declined (to confirm)” and are not strong, rule-specific assertions. They should not be counted as verified behavior until an SME or rule-specific oracle resolves them.

The build also records **16 contradiction pairs**. A representative pair is `TC-075650` (provisional decline, `FLAG`, `requires_review`) versus `TC-075652` (approval, `ASSERT`, `ready`). These may be intended negative/positive controls, but the negative side is explicitly provisional and needs review.

The two `H-NEG-APPROVE` flags (`TC-075932` and `TC-075933`) are false positives from the automated audit: ATL105 2026-4 says the Merchant Advice Code is returned only when its acceptance indicator is sent (pp. 663–664), and the Token Update First Use Indicator is returned only when its acceptance flag is sent (p. 671). Omitting those optional acceptance flags does not, by itself, require a declined financial transaction. Both cases already assert the expected response-field absence (`table_id` 030 and 043, respectively), in addition to approval.

### F5 — BR mapping is not approved; source-rule review remains open — **High**

The BR is the BUYPASS / ATL105 / Mastercard / Credit selection, but its mapping status is `candidate`; the accompanying requirements document says it was built with `--allow-unapproved`. The structural validation reports `valid: true` and no findings, but that is not SME approval or a conformance certificate.

The supporting-rule CSV has 590 rows; **354** are marked `requires_review`, **206** have confidence at or below 0.5, and **195** carry unresolved entity-reference flags. The run also reports all 196 Mastercard Credit scenarios as pending review in the traceability metadata, with 217 test cases pending SME. BR/source-rule applicability and unresolved entities need review before the mapping is approved.

### F6 — Execution readiness is low — **High**

For the primary Mastercard Credit build, only **289/1,623 (17.8%)** cases are marked ready. The remaining 1,334 are: 597 needing client input, 487 requiring review, 217 pending SME, 31 blocked verification, and 2 blocked for missing test data. The 143 device-only cases without request payloads are expected to be non-composed, but they still require their device/terminal procedure and readiness to be managed separately.

The other layers are also partial:

- **Data Element Validation:** 739/1,030 ready; **660/1,616 rules not tested**, and the build reports 15 coverage gaps.
- **Terminal & Host Operations:** 20/47 ready; **16/82 rules not tested**.

### F7 — Required data integrity checks passed; these are not a full conformance proof

Independent structural checks found:

- All three case JSONL files parse: **1,623 + 1,030 + 47 cases**, with no malformed JSON lines.
- All **3,066** test-data JSON files parse. Every case-level leg reference resolves; there are no missing or orphan test-data files. The workbook sheets also reference all 3,066 files.
- The root and two layer manifests had **0 missing and 0 changed hashes** among their listed files (2,075, 1,041, and 68 entries, respectively).
- Primary-build `NumberofSegments` values match the rendered segment counts. The eight data-element cases with a deliberately incorrect count are explicitly titled to test “Number of Segments one more than the segments sent”; they are intentional negative data, not accidental mismatches.
- Segment 153 is represented using `SegmentLengthIndicator`; the 28 instances checked contain a three-digit value. ATL105 2026-4 section 12.38 (p. 310) marks that field required, so checking the field name rather than assuming `SegmentLength` is important.

These checks establish parseability, reference integrity, manifest integrity, and selected structural properties. They do not execute requests against a host or independently certify every field value, serialized wire length, and expected response in all 3,066 files.

## BR, coverage, and artifact verdict

| Area | Verdict |
|---|---|
| BR/scenario file structure | Pass |
| BR mapping approval and rule provenance | **Not approved; review required** |
| Test-data JSON and linkage | Pass for structural/reference checks |
| Full field-level ATL105 conformance | Not certified |
| Scenario coverage | **Fail / deferred** |
| Producer flow crosswalk | **Unresolved source mapping: 0/229 rows marked generated is not zero actual guide-flow coverage** |
| Primary acceptance metrics | **Fail: seven acceptance checks false** |
| Traceability accuracy | **Fail: full-chain overstatement and aggregate count mismatch** |
| Overall | **Do not accept as complete or execution-ready** |

## Recommended closure gates

1. Obtain SME approval for the dimension mapping, source-rule applicability, and all deferred contexts; supply client inputs for cases that require them.
2. Raise coverage to the published acceptance thresholds, or explicitly revise/approve those thresholds and document residual gaps.
3. Replace generic/`FLAG` oracles with rule-specific assertions where supported; resolve the 16 contradiction pairs and reclassify the two optional-response audit flags.
4. Regenerate traceability so deferred scenarios are not labeled `FULLY_TRACED`; reconcile the aggregate leg/file totals with the 3,066 detailed paths; include aggregate documents in a package-level manifest.
5. Re-run validation against ATL105 2026-4 after regeneration, including field-level and serialized-length checks, then reassess readiness before execution.
