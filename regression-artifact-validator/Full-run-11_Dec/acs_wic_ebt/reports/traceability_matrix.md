# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-6d05e5b40d` · Filter `full-atl105` · Selection `{"network": ["ACS_WIC"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:26:33.613973+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:26:35.441828+00:00

## 1. Summary

| Metric | Value |
| --- | --- |
| Total business requirements | 1 |
| Requirements with ≥ 1 scenario | 1 |
| Requirements with ≥ 1 test case | 1 |
| Requirements fully traced to test data | 1 |
| Requirements not applicable (output-only element) | 0 |
| Requirement coverage | 100.0% |
| Full-chain coverage | 100.0% |
| Total scenarios / test cases | 112 / 183 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

_No gaps — every requirement is fully traced to test data._

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023341 |  | REJECTED_FINAL | test_data/TD-TC-023341.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023342 |  | REJECTED_FINAL | test_data/TD-TC-023342.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023343 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023343.step1.auth-only.json; step 2: test_data/TD-TC-023343.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023344 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023344.step1.auth-only.json; step 2: test_data/TD-TC-023344.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023345 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023345.step1.auth-only.json; step 2: test_data/TD-TC-023345.step2.completion.json; step 3: test_data/TD-TC-023345.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023346 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023346.step1.auth-only.json; step 2: test_data/TD-TC-023346.step2.completion.json; step 3: test_data/TD-TC-023346.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023347 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023347.step1.auth-only.json; step 2: test_data/TD-TC-023347.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023348 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023348.step1.auth-only.json; step 2: test_data/TD-TC-023348.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023349 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023349.step1.auth-only.json; step 2: test_data/TD-TC-023349.step2.cancellation.json; step 3: test_data/TD-TC-023349.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023350 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023350.step1.auth-only.json; step 2: test_data/TD-TC-023350.step2.cancellation.json; step 3: test_data/TD-TC-023350.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023351 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023351.step1.auth-only.json; step 2: test_data/TD-TC-023351.step2.completion.json; step 3: test_data/TD-TC-023351.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023352 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023352.step1.auth-only.json; step 2: test_data/TD-TC-023352.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023353 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023353.step1.auth-only.json; step 2: test_data/TD-TC-023353.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023354 |  | REJECTED_FINAL | test_data/TD-TC-023354.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023369 |  | REJECTED_FINAL | test_data/TD-TC-023369.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023370 |  | REJECTED_FINAL | test_data/TD-TC-023370.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023371 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023371.step1.auth-only.json; step 2: test_data/TD-TC-023371.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023372 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023372.step1.auth-only.json; step 2: test_data/TD-TC-023372.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023373 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023373.step1.auth-only.json; step 2: test_data/TD-TC-023373.step2.completion.json; step 3: test_data/TD-TC-023373.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023374 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023374.step1.auth-only.json; step 2: test_data/TD-TC-023374.step2.completion.json; step 3: test_data/TD-TC-023374.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023375 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023375.step1.auth-only.json; step 2: test_data/TD-TC-023375.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023376 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023376.step1.auth-only.json; step 2: test_data/TD-TC-023376.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023377 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023377.step1.auth-only.json; step 2: test_data/TD-TC-023377.step2.cancellation.json; step 3: test_data/TD-TC-023377.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023378 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023378.step1.auth-only.json; step 2: test_data/TD-TC-023378.step2.cancellation.json; step 3: test_data/TD-TC-023378.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023379 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023379.step1.auth-only.json; step 2: test_data/TD-TC-023379.step2.completion.json; step 3: test_data/TD-TC-023379.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023380 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023380.step1.auth-only.json; step 2: test_data/TD-TC-023380.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023381 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023381.step1.auth-only.json; step 2: test_data/TD-TC-023381.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-023382 |  | REJECTED_FINAL | test_data/TD-TC-023382.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023327 |  | REJECTED_FINAL | test_data/TD-TC-023327.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023328 |  | REJECTED_FINAL | test_data/TD-TC-023328.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023329 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023329.step1.auth-only.json; step 2: test_data/TD-TC-023329.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023330 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023330.step1.auth-only.json; step 2: test_data/TD-TC-023330.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023331 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023331.step1.auth-only.json; step 2: test_data/TD-TC-023331.step2.completion.json; step 3: test_data/TD-TC-023331.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023332 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023332.step1.auth-only.json; step 2: test_data/TD-TC-023332.step2.completion.json; step 3: test_data/TD-TC-023332.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023333 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023333.step1.auth-only.json; step 2: test_data/TD-TC-023333.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023334 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023334.step1.auth-only.json; step 2: test_data/TD-TC-023334.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023335 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023335.step1.auth-only.json; step 2: test_data/TD-TC-023335.step2.cancellation.json; step 3: test_data/TD-TC-023335.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023336 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023336.step1.auth-only.json; step 2: test_data/TD-TC-023336.step2.cancellation.json; step 3: test_data/TD-TC-023336.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023337 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023337.step1.auth-only.json; step 2: test_data/TD-TC-023337.step2.completion.json; step 3: test_data/TD-TC-023337.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023338 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023338.step1.auth-only.json; step 2: test_data/TD-TC-023338.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-023339 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023339.step1.auth-only.json; step 2: test_data/TD-TC-023339.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023355 |  | REJECTED_FINAL | test_data/TD-TC-023355.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023356 |  | REJECTED_FINAL | test_data/TD-TC-023356.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023357 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023357.step1.auth-only.json; step 2: test_data/TD-TC-023357.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023358 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023358.step1.auth-only.json; step 2: test_data/TD-TC-023358.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023359 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023359.step1.auth-only.json; step 2: test_data/TD-TC-023359.step2.completion.json; step 3: test_data/TD-TC-023359.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023360 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023360.step1.auth-only.json; step 2: test_data/TD-TC-023360.step2.completion.json; step 3: test_data/TD-TC-023360.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023361 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023361.step1.auth-only.json; step 2: test_data/TD-TC-023361.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023362 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023362.step1.auth-only.json; step 2: test_data/TD-TC-023362.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023363 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023363.step1.auth-only.json; step 2: test_data/TD-TC-023363.step2.cancellation.json; step 3: test_data/TD-TC-023363.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023364 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023364.step1.auth-only.json; step 2: test_data/TD-TC-023364.step2.cancellation.json; step 3: test_data/TD-TC-023364.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023365 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023365.step1.auth-only.json; step 2: test_data/TD-TC-023365.step2.completion.json; step 3: test_data/TD-TC-023365.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023366 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023366.step1.auth-only.json; step 2: test_data/TD-TC-023366.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023367 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023367.step1.auth-only.json; step 2: test_data/TD-TC-023367.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL | business_scenario | request | TC-023368 |  | REJECTED_FINAL | test_data/TD-TC-023368.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023406 |  | REJECTED_FINAL | test_data/TD-TC-023406.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023407 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023407.step1.balance-inquiry.json; step 2: test_data/TD-TC-023407.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023408 |  | REJECTED_FINAL | test_data/TD-TC-023408.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023412 |  | REJECTED_FINAL | test_data/TD-TC-023412.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023413 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023413.step1.balance-inquiry.json; step 2: test_data/TD-TC-023413.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023414 |  | REJECTED_FINAL | test_data/TD-TC-023414.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-023403 |  | REJECTED_FINAL | test_data/TD-TC-023403.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-023404 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023404.step1.balance-inquiry.json; step 2: test_data/TD-TC-023404.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023409 |  | REJECTED_FINAL | test_data/TD-TC-023409.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023410 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023410.step1.balance-inquiry.json; step 2: test_data/TD-TC-023410.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023411 |  | REJECTED_FINAL | test_data/TD-TC-023411.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023236 |  | REJECTED_FINAL | test_data/TD-TC-023236.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023238 |  | REJECTED_FINAL | test_data/TD-TC-023238.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023239 |  | REJECTED_FINAL | test_data/TD-TC-023239.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023240 |  | REJECTED_FINAL | test_data/TD-TC-023240.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023242 |  | REJECTED_FINAL | test_data/TD-TC-023242.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023243 |  | REJECTED_FINAL | test_data/TD-TC-023243.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023247 |  | REJECTED_FINAL | test_data/TD-TC-023247.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023248 |  | REJECTED_FINAL | test_data/TD-TC-023248.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023249 |  | REJECTED_FINAL | test_data/TD-TC-023249.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023250 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023250.step1.purchase.json; step 2: test_data/TD-TC-023250.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023251 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023251.step1.purchase.json; step 2: test_data/TD-TC-023251.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023252 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023252.step1.purchase.json; step 2: test_data/TD-TC-023252.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023253 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023253.step1.purchase.json; step 2: test_data/TD-TC-023253.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023254 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023254.step1.purchase.json; step 2: test_data/TD-TC-023254.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023255 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023255.step1.purchase.json; step 2: test_data/TD-TC-023255.step2.timeout-reversal.json; step 3: test_data/TD-TC-023255.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023256 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023256.step1.purchase.json; step 2: test_data/TD-TC-023256.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023257 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023257.step1.purchase.json; step 2: test_data/TD-TC-023257.step2.timeout-reversal.json; step 3: test_data/TD-TC-023257.step3.timeout-reversal.json; step 4: test_data/TD-TC-023257.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023258 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023258.step1.purchase.json; step 2: test_data/TD-TC-023258.step2.reversal.json; step 3: test_data/TD-TC-023258.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023259 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023259.step1.purchase.json; step 2: test_data/TD-TC-023259.step2.timeout-reversal.json; step 3: test_data/TD-TC-023259.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023260 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023260.step1.purchase.json; step 2: test_data/TD-TC-023260.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023262 |  | REJECTED_FINAL | test_data/TD-TC-023262.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023263 |  | REJECTED_FINAL | test_data/TD-TC-023263.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023265 |  | REJECTED_FINAL | test_data/TD-TC-023265.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023297 |  | REJECTED_FINAL | test_data/TD-TC-023297.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023299 |  | REJECTED_FINAL | test_data/TD-TC-023299.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023300 |  | REJECTED_FINAL | test_data/TD-TC-023300.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023301 |  | REJECTED_FINAL | test_data/TD-TC-023301.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023303 |  | REJECTED_FINAL | test_data/TD-TC-023303.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023304 |  | REJECTED_FINAL | test_data/TD-TC-023304.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023308 |  | REJECTED_FINAL | test_data/TD-TC-023308.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023309 |  | REJECTED_FINAL | test_data/TD-TC-023309.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023310 |  | REJECTED_FINAL | test_data/TD-TC-023310.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023311 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023311.step1.purchase.json; step 2: test_data/TD-TC-023311.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023312 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023312.step1.purchase.json; step 2: test_data/TD-TC-023312.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023313 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023313.step1.purchase.json; step 2: test_data/TD-TC-023313.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023314 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023314.step1.purchase.json; step 2: test_data/TD-TC-023314.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023315 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023315.step1.purchase.json; step 2: test_data/TD-TC-023315.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023316 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023316.step1.purchase.json; step 2: test_data/TD-TC-023316.step2.timeout-reversal.json; step 3: test_data/TD-TC-023316.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023317 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023317.step1.purchase.json; step 2: test_data/TD-TC-023317.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023318 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023318.step1.purchase.json; step 2: test_data/TD-TC-023318.step2.timeout-reversal.json; step 3: test_data/TD-TC-023318.step3.timeout-reversal.json; step 4: test_data/TD-TC-023318.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023319 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023319.step1.purchase.json; step 2: test_data/TD-TC-023319.step2.reversal.json; step 3: test_data/TD-TC-023319.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023320 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023320.step1.purchase.json; step 2: test_data/TD-TC-023320.step2.timeout-reversal.json; step 3: test_data/TD-TC-023320.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023321 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023321.step1.purchase.json; step 2: test_data/TD-TC-023321.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023323 |  | REJECTED_FINAL | test_data/TD-TC-023323.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023324 |  | REJECTED_FINAL | test_data/TD-TC-023324.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023326 |  | REJECTED_FINAL | test_data/TD-TC-023326.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023200 |  | REJECTED_FINAL | test_data/TD-TC-023200.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023202 |  | REJECTED_FINAL | test_data/TD-TC-023202.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023203 |  | REJECTED_FINAL | test_data/TD-TC-023203.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023204 |  | REJECTED_FINAL | test_data/TD-TC-023204.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023206 |  | REJECTED_FINAL | test_data/TD-TC-023206.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023207 |  | REJECTED_FINAL | test_data/TD-TC-023207.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023211 |  | REJECTED_FINAL | test_data/TD-TC-023211.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023212 |  | REJECTED_FINAL | test_data/TD-TC-023212.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023213 |  | REJECTED_FINAL | test_data/TD-TC-023213.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023214 |  | REJECTED_FINAL | test_data/TD-TC-023214.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023215 |  | REJECTED_FINAL | test_data/TD-TC-023215.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023216 |  | REJECTED_FINAL | test_data/TD-TC-023216.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023217 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023217.step1.purchase.json; step 2: test_data/TD-TC-023217.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023218 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023218.step1.purchase.json; step 2: test_data/TD-TC-023218.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023219 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023219.step1.purchase.json; step 2: test_data/TD-TC-023219.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023220 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023220.step1.purchase.json; step 2: test_data/TD-TC-023220.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023221 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023221.step1.purchase.json; step 2: test_data/TD-TC-023221.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023222 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023222.step1.purchase.json; step 2: test_data/TD-TC-023222.step2.timeout-reversal.json; step 3: test_data/TD-TC-023222.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023223 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023223.step1.purchase.json; step 2: test_data/TD-TC-023223.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023224 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023224.step1.purchase.json; step 2: test_data/TD-TC-023224.step2.timeout-reversal.json; step 3: test_data/TD-TC-023224.step3.timeout-reversal.json; step 4: test_data/TD-TC-023224.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023225 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023225.step1.purchase.json; step 2: test_data/TD-TC-023225.step2.reversal.json; step 3: test_data/TD-TC-023225.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023226 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023226.step1.purchase.json; step 2: test_data/TD-TC-023226.step2.timeout-reversal.json; step 3: test_data/TD-TC-023226.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023227 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023227.step1.purchase.json; step 2: test_data/TD-TC-023227.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023230 |  | REJECTED_FINAL | test_data/TD-TC-023230.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023232 |  | REJECTED_FINAL | test_data/TD-TC-023232.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023233 |  | REJECTED_FINAL | test_data/TD-TC-023233.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023234 |  | REJECTED_FINAL | test_data/TD-TC-023234.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023235 |  | REJECTED_FINAL | test_data/TD-TC-023235.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023266 |  | REJECTED_FINAL | test_data/TD-TC-023266.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023268 |  | REJECTED_FINAL | test_data/TD-TC-023268.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023269 |  | REJECTED_FINAL | test_data/TD-TC-023269.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023270 |  | REJECTED_FINAL | test_data/TD-TC-023270.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023272 |  | REJECTED_FINAL | test_data/TD-TC-023272.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023273 |  | REJECTED_FINAL | test_data/TD-TC-023273.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023277 |  | REJECTED_FINAL | test_data/TD-TC-023277.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023278 |  | REJECTED_FINAL | test_data/TD-TC-023278.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023279 |  | REJECTED_FINAL | test_data/TD-TC-023279.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023280 |  | REJECTED_FINAL | test_data/TD-TC-023280.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023281 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023281.step1.purchase.json; step 2: test_data/TD-TC-023281.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023282 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023282.step1.purchase.json; step 2: test_data/TD-TC-023282.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023283 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023283.step1.purchase.json; step 2: test_data/TD-TC-023283.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023284 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023284.step1.purchase.json; step 2: test_data/TD-TC-023284.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023285 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023285.step1.purchase.json; step 2: test_data/TD-TC-023285.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023286 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023286.step1.purchase.json; step 2: test_data/TD-TC-023286.step2.timeout-reversal.json; step 3: test_data/TD-TC-023286.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023287 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023287.step1.purchase.json; step 2: test_data/TD-TC-023287.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023288 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023288.step1.purchase.json; step 2: test_data/TD-TC-023288.step2.timeout-reversal.json; step 3: test_data/TD-TC-023288.step3.timeout-reversal.json; step 4: test_data/TD-TC-023288.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023289 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023289.step1.purchase.json; step 2: test_data/TD-TC-023289.step2.reversal.json; step 3: test_data/TD-TC-023289.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023290 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023290.step1.purchase.json; step 2: test_data/TD-TC-023290.step2.timeout-reversal.json; step 3: test_data/TD-TC-023290.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023291 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023291.step1.purchase.json; step 2: test_data/TD-TC-023291.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023293 |  | REJECTED_FINAL | test_data/TD-TC-023293.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023294 |  | REJECTED_FINAL | test_data/TD-TC-023294.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL | business_scenario | request | TC-023296 |  | REJECTED_FINAL | test_data/TD-TC-023296.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023388 |  | REJECTED_FINAL | test_data/TD-TC-023388.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023389 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023389.step1.return.json; step 2: test_data/TD-TC-023389.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023390 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023390.step1.return.json; step 2: test_data/TD-TC-023390.step2.void-return.json; step 3: test_data/TD-TC-023390.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023391 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023391.step1.return.json; step 2: test_data/TD-TC-023391.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023392 |  | REJECTED_FINAL | test_data/TD-TC-023392.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023398 |  | REJECTED_FINAL | test_data/TD-TC-023398.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023399 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023399.step1.return.json; step 2: test_data/TD-TC-023399.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023400 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023400.step1.return.json; step 2: test_data/TD-TC-023400.step2.void-return.json; step 3: test_data/TD-TC-023400.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023401 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023401.step1.return.json; step 2: test_data/TD-TC-023401.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023402 |  | REJECTED_FINAL | test_data/TD-TC-023402.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE | business_scenario | request | TC-023383 |  | REJECTED_FINAL | test_data/TD-TC-023383.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE | business_scenario | request | TC-023384 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023384.step1.return.json; step 2: test_data/TD-TC-023384.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE | business_scenario | request | TC-023385 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023385.step1.return.json; step 2: test_data/TD-TC-023385.step2.void-return.json; step 3: test_data/TD-TC-023385.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE | business_scenario | request | TC-023386 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023386.step1.return.json; step 2: test_data/TD-TC-023386.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL | business_scenario | request | TC-023393 |  | REJECTED_FINAL | test_data/TD-TC-023393.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL | business_scenario | request | TC-023394 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023394.step1.return.json; step 2: test_data/TD-TC-023394.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL | business_scenario | request | TC-023395 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023395.step1.return.json; step 2: test_data/TD-TC-023395.step2.void-return.json; step 3: test_data/TD-TC-023395.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL | business_scenario | request | TC-023396 |  | REJECTED_FINAL | step 1: test_data/TD-TC-023396.step1.return.json; step 2: test_data/TD-TC-023396.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL | business_scenario | request | TC-023397 |  | REJECTED_FINAL | test_data/TD-TC-023397.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-8BE43F6B | BUYPASS ATL105 ACS WIC EBT | TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-8BE43F6B — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 ACS WIC EBT
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023341** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023341 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023341.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023342** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023342 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023342.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023343** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023343 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023343.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023343.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023343.step2.cancellation.json`
  - **TC-023344** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023344 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023344.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023344.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023344.step2.completion.json`
  - **TC-023345** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023345 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023345.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023345.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023345.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-023345.step3.reversal.json`
  - **TC-023346** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023346 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023346.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023346.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023346.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023346.step3.timeout-reversal.json`
  - **TC-023347** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023347 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023347.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023347.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023347.step2.completion.json`
  - **TC-023348** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023348 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023348.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023348.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023348.step2.completion.json`
  - **TC-023349** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023349 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023349.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023349.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023349.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-023349.step3.cancellation.json`
  - **TC-023350** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023350 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023350.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023350.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023350.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023350.step3.totals.json`
  - **TC-023351** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023351 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023351.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023351.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023351.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023351.step3.totals.json`
  - **TC-023352** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023352 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023352.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023352.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023352.step2.totals.json`
  - **TC-023353** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023353 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023353.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023353.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023353.step2.completion.json`
  - **TC-023354** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe — TC-023354 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023354.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023369** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023369 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023369.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023370** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023370 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023370.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023371** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023371 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023371.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023371.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023371.step2.cancellation.json`
  - **TC-023372** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023372 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023372.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023372.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023372.step2.completion.json`
  - **TC-023373** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023373 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023373.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023373.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023373.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-023373.step3.reversal.json`
  - **TC-023374** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023374 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023374.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023374.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023374.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023374.step3.timeout-reversal.json`
  - **TC-023375** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023375 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023375.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023375.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023375.step2.completion.json`
  - **TC-023376** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023376 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023376.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023376.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023376.step2.completion.json`
  - **TC-023377** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023377 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023377.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023377.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023377.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-023377.step3.cancellation.json`
  - **TC-023378** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023378 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023378.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023378.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023378.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023378.step3.totals.json`
  - **TC-023379** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023379 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023379.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023379.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023379.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023379.step3.totals.json`
  - **TC-023380** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023380 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023380.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023380.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023380.step2.totals.json`
  - **TC-023381** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023381 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023381.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023381.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023381.step2.completion.json`
  - **TC-023382** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device — TC-023382 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023382.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023327** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023327 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023327.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023328** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023328 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023328.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023329** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023329 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023329.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023329.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023329.step2.cancellation.json`
  - **TC-023330** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023330 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023330.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023330.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023330.step2.completion.json`
  - **TC-023331** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023331 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023331.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023331.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023331.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-023331.step3.reversal.json`
  - **TC-023332** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023332 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023332.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023332.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023332.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023332.step3.timeout-reversal.json`
  - **TC-023333** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023333 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023333.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023333.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023333.step2.completion.json`
  - **TC-023334** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023334 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023334.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023334.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023334.step2.completion.json`
  - **TC-023335** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023335 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023335.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023335.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023335.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-023335.step3.cancellation.json`
  - **TC-023336** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023336 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023336.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023336.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023336.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023336.step3.totals.json`
  - **TC-023337** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023337 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023337.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023337.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023337.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023337.step3.totals.json`
  - **TC-023338** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023338 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023338.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023338.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023338.step2.totals.json`
  - **TC-023339** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe — TC-023339 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023339.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023339.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023339.step2.completion.json`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023355** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023355 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023355.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023356** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023356 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023356.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023357** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023357 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023357.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023357.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023357.step2.cancellation.json`
  - **TC-023358** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023358 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023358.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023358.step2.completion.json`
  - **TC-023359** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023359 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023359.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023359.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023359.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-023359.step3.reversal.json`
  - **TC-023360** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023360 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023360.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023360.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023360.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023360.step3.timeout-reversal.json`
  - **TC-023361** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023361 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023361.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023361.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023361.step2.completion.json`
  - **TC-023362** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023362 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023362.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023362.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023362.step2.completion.json`
  - **TC-023363** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023363 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023363.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023363.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023363.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-023363.step3.cancellation.json`
  - **TC-023364** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023364 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023364.step1.auth-only.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023364.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-023364.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023364.step3.totals.json`
  - **TC-023365** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023365 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023365.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023365.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023365.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023365.step3.totals.json`
  - **TC-023366** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023366 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023366.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023366.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023366.step2.totals.json`
  - **TC-023367** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023367 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023367.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023367.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023367.step2.completion.json`
  - **TC-023368** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed — TC-023368 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023368.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023406** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023406 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023406.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023407** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023407 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023407.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023407.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023407.step2.totals.json`
  - **TC-023408** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023408 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023408.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023412** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023412 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023412.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023413** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023413 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023413.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023413.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023413.step2.totals.json`
  - **TC-023414** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023414 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023414.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023403** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe — TC-023403 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023403.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023404** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe — TC-023404 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023404.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023404.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023404.step2.totals.json`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023409** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed — TC-023409 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023409.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023410** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed — TC-023410 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023410.step1.balance-inquiry.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `101.SegmentLength = 131` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023410.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023410.step2.totals.json`
  - **TC-023411** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed — TC-023411 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023411.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023236** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023236 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023236.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023238** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023238 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023238.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023239** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023239 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023239.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023240** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023240 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023240.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023242** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023242 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023242.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023243** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023243 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023243.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023247** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023247 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023247.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023248** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023248 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023248.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023249** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023249 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023249.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023250** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023250 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023250.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023250.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023250.step2.reversal.json`
  - **TC-023251** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023251 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023251.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023251.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023251.step2.timeout-reversal.json`
  - **TC-023252** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023252 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023252.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023252.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023252.step2.void.json`
  - **TC-023253** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023253 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023253.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023253.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023253.step2.timeout-reversal.json`
  - **TC-023254** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023254 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023254.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023254.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023254.step2.split-tender.json`
  - **TC-023255** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023255 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023255.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023255.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023255.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023255.step3.purchase.json`
  - **TC-023256** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023256 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023256.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023256.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023256.step2.timeout-reversal.json`
  - **TC-023257** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023257 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023257.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023257.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023257.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023257.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023257.step4.timeout-reversal.json`
  - **TC-023258** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023258 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023258.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023258.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023258.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023258.step3.totals.json`
  - **TC-023259** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023259 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023259.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023259.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023259.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023259.step3.totals.json`
  - **TC-023260** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023260 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023260.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023260.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023260.step2.totals.json`
  - **TC-023262** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023262 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023262.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023263** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023263 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023263.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023265** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023265 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023265.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023297** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023297 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023297.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023299** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023299 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023299.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023300** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023300 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023300.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023301** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023301 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023301.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023303** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023303 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023303.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023304** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023304 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023304.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023308** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023308 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023308.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023309** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023309 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023309.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023310** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023310 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023310.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023311** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023311 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023311.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023311.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023311.step2.reversal.json`
  - **TC-023312** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023312 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023312.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023312.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023312.step2.timeout-reversal.json`
  - **TC-023313** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023313 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023313.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023313.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023313.step2.void.json`
  - **TC-023314** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023314 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023314.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023314.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023314.step2.timeout-reversal.json`
  - **TC-023315** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023315 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023315.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023315.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023315.step2.split-tender.json`
  - **TC-023316** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023316 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023316.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023316.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023316.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023316.step3.purchase.json`
  - **TC-023317** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023317 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023317.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023317.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023317.step2.timeout-reversal.json`
  - **TC-023318** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023318 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023318.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023318.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023318.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023318.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023318.step4.timeout-reversal.json`
  - **TC-023319** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023319 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023319.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023319.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023319.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023319.step3.totals.json`
  - **TC-023320** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023320 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023320.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023320.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023320.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023320.step3.totals.json`
  - **TC-023321** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023321 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023321.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023321.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023321.step2.totals.json`
  - **TC-023323** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023323 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023323.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023324** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023324 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023324.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023326** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023326 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023326.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023200** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023200 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023200.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023202** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023202 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023202.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023203** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023203 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023203.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023204** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023204 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023204.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023206** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023206 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023206.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023207** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023207 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023207.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023211** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023211 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023211.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023212** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023212 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023212.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023213** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023213 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023213.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023214** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023214 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023214.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023215** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023215 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023215.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023216** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023216 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023216.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023217** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023217 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023217.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023217.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023217.step2.reversal.json`
  - **TC-023218** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023218 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023218.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023218.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023218.step2.timeout-reversal.json`
  - **TC-023219** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023219 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023219.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023219.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023219.step2.void.json`
  - **TC-023220** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023220 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023220.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023220.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023220.step2.timeout-reversal.json`
  - **TC-023221** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023221 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023221.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023221.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023221.step2.split-tender.json`
  - **TC-023222** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023222 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023222.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023222.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023222.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023222.step3.purchase.json`
  - **TC-023223** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023223 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023223.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023223.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023223.step2.timeout-reversal.json`
  - **TC-023224** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023224 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023224.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023224.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023224.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023224.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023224.step4.timeout-reversal.json`
  - **TC-023225** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023225 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023225.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023225.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023225.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023225.step3.totals.json`
  - **TC-023226** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023226 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023226.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023226.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023226.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023226.step3.totals.json`
  - **TC-023227** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023227 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023227.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023227.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023227.step2.totals.json`
  - **TC-023230** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023230 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023230.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023232** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023232 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023232.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023233** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023233 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023233.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023234** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023234 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023234.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023235** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe — TC-023235 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023235.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023266** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023266 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023266.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023268** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023268 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023268.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023269** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023269 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023269.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023270** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023270 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023270.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023272** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023272 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023272.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023273** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023273 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023273.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023277** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023277 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023277.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023278** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023278 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023278.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023279** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023279 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023279.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023280** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023280 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023280.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023281** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023281 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023281.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023281.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023281.step2.reversal.json`
  - **TC-023282** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023282 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023282.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023282.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023282.step2.timeout-reversal.json`
  - **TC-023283** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023283 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023283.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023283.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023283.step2.void.json`
  - **TC-023284** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023284 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023284.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023284.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023284.step2.timeout-reversal.json`
  - **TC-023285** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023285 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023285.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023285.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023285.step2.split-tender.json`
  - **TC-023286** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023286 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023286.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023286.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023286.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023286.step3.purchase.json`
  - **TC-023287** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023287 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023287.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023287.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023287.step2.timeout-reversal.json`
  - **TC-023288** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023288 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023288.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023288.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023288.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023288.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023288.step4.timeout-reversal.json`
  - **TC-023289** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023289 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023289.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023289.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023289.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023289.step3.totals.json`
  - **TC-023290** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023290 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023290.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023290.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023290.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023290.step3.totals.json`
  - **TC-023291** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023291 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023291.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023291.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023291.step2.totals.json`
  - **TC-023293** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023293 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023293.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023294** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023294 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023294.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023296** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed — TC-023296 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023296.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023388** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe — TC-023388 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023388.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023389** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe — TC-023389 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023389.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023389.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023389.step2.void-return.json`
  - **TC-023390** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe — TC-023390 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023390.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023390.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023390.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023390.step3.totals.json`
  - **TC-023391** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe — TC-023391 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023391.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023391.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023391.step2.totals.json`
  - **TC-023392** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe — TC-023392 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023392.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023398** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023398 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023398.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023399** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023399 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023399.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023399.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023399.step2.void-return.json`
  - **TC-023400** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023400 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023400.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023400.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023400.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023400.step3.totals.json`
  - **TC-023401** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023401 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023401.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023401.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023401.step2.totals.json`
  - **TC-023402** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023402 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023402.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023383** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe — TC-023383 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023383.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023384** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe — TC-023384 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023384.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023384.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023384.step2.void-return.json`
  - **TC-023385** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe — TC-023385 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023385.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023385.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023385.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023385.step3.totals.json`
  - **TC-023386** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe — TC-023386 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023386.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023386.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023386.step2.totals.json`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023393** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed — TC-023393 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023393.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023394** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed — TC-023394 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023394.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023394.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023394.step2.void-return.json`
  - **TC-023395** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed — TC-023395 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023395.step1.return.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023395.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023395.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023395.step3.totals.json`
  - **TC-023396** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed — TC-023396 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023396.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023396.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023396.step2.totals.json`
  - **TC-023397** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed — TC-023397 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-023397.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-ACS_WIC-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

_No orphaned or unresolved links._
## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
