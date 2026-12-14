# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-9304526272` · Filter `full-atl105` · Selection `{"network": ["ACCEL"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:36:20.027152+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:36:21.886891+00:00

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
| Total scenarios / test cases | 175 / 401 |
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
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007446 |  | PASS | test_data/TD-TC-007446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007447 |  | PASS | test_data/TD-TC-007447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007448 |  | PASS | test_data/TD-TC-007448.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007449 |  | PASS | test_data/TD-TC-007449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007450 |  | PASS | step 1: test_data/TD-TC-007450.step1.auth-only.json; step 2: test_data/TD-TC-007450.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007451 |  | PASS | step 1: test_data/TD-TC-007451.step1.auth-only.json; step 2: test_data/TD-TC-007451.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007452 |  | PASS | step 1: test_data/TD-TC-007452.step1.auth-only.json; step 2: test_data/TD-TC-007452.step2.completion.json; step 3: test_data/TD-TC-007452.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007453 |  | PASS | step 1: test_data/TD-TC-007453.step1.auth-only.json; step 2: test_data/TD-TC-007453.step2.completion.json; step 3: test_data/TD-TC-007453.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007454 |  | PASS | step 1: test_data/TD-TC-007454.step1.auth-only.json; step 2: test_data/TD-TC-007454.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007455 |  | PASS | step 1: test_data/TD-TC-007455.step1.auth-only.json; step 2: test_data/TD-TC-007455.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007456 |  | PASS | step 1: test_data/TD-TC-007456.step1.auth-only.json; step 2: test_data/TD-TC-007456.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007457 |  | PASS | step 1: test_data/TD-TC-007457.step1.auth-only.json; step 2: test_data/TD-TC-007457.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007458 |  | PASS | step 1: test_data/TD-TC-007458.step1.auth-only.json; step 2: test_data/TD-TC-007458.step2.cancellation.json; step 3: test_data/TD-TC-007458.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007459 |  | PASS | step 1: test_data/TD-TC-007459.step1.auth-only.json; step 2: test_data/TD-TC-007459.step2.cancellation.json; step 3: test_data/TD-TC-007459.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007460 |  | PASS | step 1: test_data/TD-TC-007460.step1.auth-only.json; step 2: test_data/TD-TC-007460.step2.completion.json; step 3: test_data/TD-TC-007460.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007461 |  | PASS | step 1: test_data/TD-TC-007461.step1.auth-only.json; step 2: test_data/TD-TC-007461.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007462 |  | PASS | step 1: test_data/TD-TC-007462.step1.auth-only.json; step 2: test_data/TD-TC-007462.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007463 |  | PASS | test_data/TD-TC-007463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007482 |  | PASS | test_data/TD-TC-007482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007483 |  | PASS | test_data/TD-TC-007483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007484 |  | PASS | test_data/TD-TC-007484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007485 |  | PASS | test_data/TD-TC-007485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007486 |  | PASS | step 1: test_data/TD-TC-007486.step1.auth-only.json; step 2: test_data/TD-TC-007486.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007487 |  | PASS | step 1: test_data/TD-TC-007487.step1.auth-only.json; step 2: test_data/TD-TC-007487.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007488 |  | PASS | step 1: test_data/TD-TC-007488.step1.auth-only.json; step 2: test_data/TD-TC-007488.step2.completion.json; step 3: test_data/TD-TC-007488.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007489 |  | PASS | step 1: test_data/TD-TC-007489.step1.auth-only.json; step 2: test_data/TD-TC-007489.step2.completion.json; step 3: test_data/TD-TC-007489.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007490 |  | PASS | step 1: test_data/TD-TC-007490.step1.auth-only.json; step 2: test_data/TD-TC-007490.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007491 |  | PASS | step 1: test_data/TD-TC-007491.step1.auth-only.json; step 2: test_data/TD-TC-007491.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007492 |  | PASS | step 1: test_data/TD-TC-007492.step1.auth-only.json; step 2: test_data/TD-TC-007492.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007493 |  | PASS | step 1: test_data/TD-TC-007493.step1.auth-only.json; step 2: test_data/TD-TC-007493.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007494 |  | PASS | step 1: test_data/TD-TC-007494.step1.auth-only.json; step 2: test_data/TD-TC-007494.step2.cancellation.json; step 3: test_data/TD-TC-007494.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007495 |  | PASS | step 1: test_data/TD-TC-007495.step1.auth-only.json; step 2: test_data/TD-TC-007495.step2.cancellation.json; step 3: test_data/TD-TC-007495.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007496 |  | PASS | step 1: test_data/TD-TC-007496.step1.auth-only.json; step 2: test_data/TD-TC-007496.step2.completion.json; step 3: test_data/TD-TC-007496.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007497 |  | PASS | step 1: test_data/TD-TC-007497.step1.auth-only.json; step 2: test_data/TD-TC-007497.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007498 |  | PASS | step 1: test_data/TD-TC-007498.step1.auth-only.json; step 2: test_data/TD-TC-007498.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-007499 |  | PASS | test_data/TD-TC-007499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007385 |  | PASS | test_data/TD-TC-007385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007386 |  | PASS | test_data/TD-TC-007386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007387 |  | PASS | test_data/TD-TC-007387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007388 |  | PASS | test_data/TD-TC-007388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007389 |  | PASS | step 1: test_data/TD-TC-007389.step1.auth-only.json; step 2: test_data/TD-TC-007389.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007390 |  | PASS | step 1: test_data/TD-TC-007390.step1.auth-only.json; step 2: test_data/TD-TC-007390.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007391 |  | PASS | step 1: test_data/TD-TC-007391.step1.auth-only.json; step 2: test_data/TD-TC-007391.step2.completion.json; step 3: test_data/TD-TC-007391.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007392 |  | PASS | step 1: test_data/TD-TC-007392.step1.auth-only.json; step 2: test_data/TD-TC-007392.step2.completion.json; step 3: test_data/TD-TC-007392.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007393 |  | PASS | step 1: test_data/TD-TC-007393.step1.auth-only.json; step 2: test_data/TD-TC-007393.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007394 |  | PASS | step 1: test_data/TD-TC-007394.step1.auth-only.json; step 2: test_data/TD-TC-007394.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007395 |  | PASS | step 1: test_data/TD-TC-007395.step1.auth-only.json; step 2: test_data/TD-TC-007395.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007396 |  | PASS | step 1: test_data/TD-TC-007396.step1.auth-only.json; step 2: test_data/TD-TC-007396.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007397 |  | PASS | step 1: test_data/TD-TC-007397.step1.auth-only.json; step 2: test_data/TD-TC-007397.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007398 |  | PASS | step 1: test_data/TD-TC-007398.step1.auth-only.json; step 2: test_data/TD-TC-007398.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007399 |  | PASS | step 1: test_data/TD-TC-007399.step1.auth-only.json; step 2: test_data/TD-TC-007399.step2.cancellation.json; step 3: test_data/TD-TC-007399.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007400 |  | PASS | step 1: test_data/TD-TC-007400.step1.auth-only.json; step 2: test_data/TD-TC-007400.step2.cancellation.json; step 3: test_data/TD-TC-007400.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007401 |  | PASS | step 1: test_data/TD-TC-007401.step1.auth-only.json; step 2: test_data/TD-TC-007401.step2.completion.json; step 3: test_data/TD-TC-007401.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007402 |  | PASS | step 1: test_data/TD-TC-007402.step1.auth-only.json; step 2: test_data/TD-TC-007402.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007403 |  | PASS | test_data/TD-TC-007403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007404 |  | PASS | step 1: test_data/TD-TC-007404.step1.auth-only.json; step 2: test_data/TD-TC-007404.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007406 |  | PASS | test_data/TD-TC-007406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-007586 |  | PASS | test_data/TD-TC-007586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007407 |  | PASS | test_data/TD-TC-007407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007408 |  | PASS | test_data/TD-TC-007408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007409 |  | PASS | test_data/TD-TC-007409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007410 |  | PASS | test_data/TD-TC-007410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007411 |  | PASS | step 1: test_data/TD-TC-007411.step1.auth-only.json; step 2: test_data/TD-TC-007411.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007412 |  | PASS | step 1: test_data/TD-TC-007412.step1.auth-only.json; step 2: test_data/TD-TC-007412.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007413 |  | PASS | step 1: test_data/TD-TC-007413.step1.auth-only.json; step 2: test_data/TD-TC-007413.step2.completion.json; step 3: test_data/TD-TC-007413.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007414 |  | PASS | step 1: test_data/TD-TC-007414.step1.auth-only.json; step 2: test_data/TD-TC-007414.step2.completion.json; step 3: test_data/TD-TC-007414.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007415 |  | PASS | step 1: test_data/TD-TC-007415.step1.auth-only.json; step 2: test_data/TD-TC-007415.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007416 |  | PASS | step 1: test_data/TD-TC-007416.step1.auth-only.json; step 2: test_data/TD-TC-007416.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007417 |  | PASS | step 1: test_data/TD-TC-007417.step1.auth-only.json; step 2: test_data/TD-TC-007417.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007418 |  | PASS | step 1: test_data/TD-TC-007418.step1.auth-only.json; step 2: test_data/TD-TC-007418.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007419 |  | PASS | step 1: test_data/TD-TC-007419.step1.auth-only.json; step 2: test_data/TD-TC-007419.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007420 |  | PASS | step 1: test_data/TD-TC-007420.step1.auth-only.json; step 2: test_data/TD-TC-007420.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007421 |  | PASS | step 1: test_data/TD-TC-007421.step1.auth-only.json; step 2: test_data/TD-TC-007421.step2.cancellation.json; step 3: test_data/TD-TC-007421.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007422 |  | PASS | step 1: test_data/TD-TC-007422.step1.auth-only.json; step 2: test_data/TD-TC-007422.step2.cancellation.json; step 3: test_data/TD-TC-007422.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007423 |  | PASS | step 1: test_data/TD-TC-007423.step1.auth-only.json; step 2: test_data/TD-TC-007423.step2.completion.json; step 3: test_data/TD-TC-007423.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007424 |  | PASS | step 1: test_data/TD-TC-007424.step1.auth-only.json; step 2: test_data/TD-TC-007424.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007425 |  | PASS | test_data/TD-TC-007425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007426 |  | PASS | step 1: test_data/TD-TC-007426.step1.auth-only.json; step 2: test_data/TD-TC-007426.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007578 |  | PASS | test_data/TD-TC-007578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-007584 |  | PASS | test_data/TD-TC-007584.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007464 |  | PASS | test_data/TD-TC-007464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007465 |  | PASS | test_data/TD-TC-007465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007466 |  | PASS | test_data/TD-TC-007466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007467 |  | PASS | test_data/TD-TC-007467.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007468 |  | PASS | step 1: test_data/TD-TC-007468.step1.auth-only.json; step 2: test_data/TD-TC-007468.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007469 |  | PASS | step 1: test_data/TD-TC-007469.step1.auth-only.json; step 2: test_data/TD-TC-007469.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007470 |  | PASS | step 1: test_data/TD-TC-007470.step1.auth-only.json; step 2: test_data/TD-TC-007470.step2.completion.json; step 3: test_data/TD-TC-007470.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007471 |  | PASS | step 1: test_data/TD-TC-007471.step1.auth-only.json; step 2: test_data/TD-TC-007471.step2.completion.json; step 3: test_data/TD-TC-007471.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007472 |  | PASS | step 1: test_data/TD-TC-007472.step1.auth-only.json; step 2: test_data/TD-TC-007472.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007473 |  | PASS | step 1: test_data/TD-TC-007473.step1.auth-only.json; step 2: test_data/TD-TC-007473.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007474 |  | PASS | step 1: test_data/TD-TC-007474.step1.auth-only.json; step 2: test_data/TD-TC-007474.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007475 |  | PASS | step 1: test_data/TD-TC-007475.step1.auth-only.json; step 2: test_data/TD-TC-007475.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007476 |  | PASS | step 1: test_data/TD-TC-007476.step1.auth-only.json; step 2: test_data/TD-TC-007476.step2.cancellation.json; step 3: test_data/TD-TC-007476.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007477 |  | PASS | step 1: test_data/TD-TC-007477.step1.auth-only.json; step 2: test_data/TD-TC-007477.step2.cancellation.json; step 3: test_data/TD-TC-007477.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007478 |  | PASS | step 1: test_data/TD-TC-007478.step1.auth-only.json; step 2: test_data/TD-TC-007478.step2.completion.json; step 3: test_data/TD-TC-007478.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007479 |  | PASS | step 1: test_data/TD-TC-007479.step1.auth-only.json; step 2: test_data/TD-TC-007479.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007480 |  | PASS | step 1: test_data/TD-TC-007480.step1.auth-only.json; step 2: test_data/TD-TC-007480.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-007481 |  | PASS | test_data/TD-TC-007481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007428 |  | PASS | test_data/TD-TC-007428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007429 |  | PASS | test_data/TD-TC-007429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007430 |  | PASS | test_data/TD-TC-007430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007431 |  | PASS | test_data/TD-TC-007431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007432 |  | PASS | step 1: test_data/TD-TC-007432.step1.auth-only.json; step 2: test_data/TD-TC-007432.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007433 |  | PASS | step 1: test_data/TD-TC-007433.step1.auth-only.json; step 2: test_data/TD-TC-007433.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007434 |  | PASS | step 1: test_data/TD-TC-007434.step1.auth-only.json; step 2: test_data/TD-TC-007434.step2.completion.json; step 3: test_data/TD-TC-007434.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007435 |  | PASS | step 1: test_data/TD-TC-007435.step1.auth-only.json; step 2: test_data/TD-TC-007435.step2.completion.json; step 3: test_data/TD-TC-007435.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007436 |  | PASS | step 1: test_data/TD-TC-007436.step1.auth-only.json; step 2: test_data/TD-TC-007436.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007437 |  | PASS | step 1: test_data/TD-TC-007437.step1.auth-only.json; step 2: test_data/TD-TC-007437.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007438 |  | PASS | step 1: test_data/TD-TC-007438.step1.auth-only.json; step 2: test_data/TD-TC-007438.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007439 |  | PASS | step 1: test_data/TD-TC-007439.step1.auth-only.json; step 2: test_data/TD-TC-007439.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007440 |  | PASS | step 1: test_data/TD-TC-007440.step1.auth-only.json; step 2: test_data/TD-TC-007440.step2.cancellation.json; step 3: test_data/TD-TC-007440.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007441 |  | PASS | step 1: test_data/TD-TC-007441.step1.auth-only.json; step 2: test_data/TD-TC-007441.step2.cancellation.json; step 3: test_data/TD-TC-007441.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007442 |  | PASS | step 1: test_data/TD-TC-007442.step1.auth-only.json; step 2: test_data/TD-TC-007442.step2.completion.json; step 3: test_data/TD-TC-007442.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007443 |  | PASS | step 1: test_data/TD-TC-007443.step1.auth-only.json; step 2: test_data/TD-TC-007443.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-007444 |  | PASS | step 1: test_data/TD-TC-007444.step1.auth-only.json; step 2: test_data/TD-TC-007444.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007563 |  | PASS | test_data/TD-TC-007563.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007564 |  | PASS | test_data/TD-TC-007564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007565 |  | PASS | test_data/TD-TC-007565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007566 |  | PASS | step 1: test_data/TD-TC-007566.step1.balance-inquiry.json; step 2: test_data/TD-TC-007566.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007567 |  | PASS | test_data/TD-TC-007567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007573 |  | PASS | test_data/TD-TC-007573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007574 |  | PASS | test_data/TD-TC-007574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007575 |  | PASS | test_data/TD-TC-007575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007576 |  | PASS | step 1: test_data/TD-TC-007576.step1.balance-inquiry.json; step 2: test_data/TD-TC-007576.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-007577 |  | PASS | test_data/TD-TC-007577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007545 |  | PASS | test_data/TD-TC-007545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007546 |  | PASS | test_data/TD-TC-007546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007547 |  | PASS | test_data/TD-TC-007547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007548 |  | PASS | step 1: test_data/TD-TC-007548.step1.balance-inquiry.json; step 2: test_data/TD-TC-007548.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007549 |  | PASS | test_data/TD-TC-007549.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007551 |  | PASS | test_data/TD-TC-007551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007579 |  | PASS | test_data/TD-TC-007579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-007582 |  | PASS | test_data/TD-TC-007582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-007552 |  | PASS | test_data/TD-TC-007552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-007553 |  | PASS | test_data/TD-TC-007553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-007554 |  | PASS | test_data/TD-TC-007554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-007555 |  | PASS | step 1: test_data/TD-TC-007555.step1.balance-inquiry.json; step 2: test_data/TD-TC-007555.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-007556 |  | PASS | test_data/TD-TC-007556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-007585 |  | PASS | test_data/TD-TC-007585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-007568 |  | PASS | test_data/TD-TC-007568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-007569 |  | PASS | test_data/TD-TC-007569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-007570 |  | PASS | test_data/TD-TC-007570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-007571 |  | PASS | step 1: test_data/TD-TC-007571.step1.balance-inquiry.json; step 2: test_data/TD-TC-007571.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-007572 |  | PASS | test_data/TD-TC-007572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-007558 |  | PASS | test_data/TD-TC-007558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-007559 |  | PASS | test_data/TD-TC-007559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-007560 |  | PASS | test_data/TD-TC-007560.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-007561 |  | PASS | step 1: test_data/TD-TC-007561.step1.balance-inquiry.json; step 2: test_data/TD-TC-007561.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007228 |  | PASS | test_data/TD-TC-007228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007229 |  | PASS | test_data/TD-TC-007229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007230 |  | PASS | test_data/TD-TC-007230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007232 |  | PASS | test_data/TD-TC-007232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007233 |  | PASS | test_data/TD-TC-007233.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007234 |  | PASS | test_data/TD-TC-007234.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007235 |  | PASS | test_data/TD-TC-007235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007236 |  | PASS | test_data/TD-TC-007236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007238 |  | PASS | test_data/TD-TC-007238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007239 |  | PASS | test_data/TD-TC-007239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007246 |  | PASS | test_data/TD-TC-007246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007247 |  | PASS | test_data/TD-TC-007247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007248 |  | PASS | test_data/TD-TC-007248.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007249 |  | PASS | test_data/TD-TC-007249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007250 |  | PASS | step 1: test_data/TD-TC-007250.step1.purchase.json; step 2: test_data/TD-TC-007250.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007251 |  | PASS | step 1: test_data/TD-TC-007251.step1.purchase.json; step 2: test_data/TD-TC-007251.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007252 |  | PASS | step 1: test_data/TD-TC-007252.step1.purchase.json; step 2: test_data/TD-TC-007252.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007253 |  | PASS | step 1: test_data/TD-TC-007253.step1.purchase.json; step 2: test_data/TD-TC-007253.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007254 |  | PASS | step 1: test_data/TD-TC-007254.step1.purchase.json; step 2: test_data/TD-TC-007254.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007255 |  | PASS | step 1: test_data/TD-TC-007255.step1.purchase.json; step 2: test_data/TD-TC-007255.step2.timeout-reversal.json; step 3: test_data/TD-TC-007255.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007256 |  | PASS | step 1: test_data/TD-TC-007256.step1.purchase.json; step 2: test_data/TD-TC-007256.step2.timeout-reversal.json; step 3: test_data/TD-TC-007256.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007257 |  | PASS | step 1: test_data/TD-TC-007257.step1.purchase.json; step 2: test_data/TD-TC-007257.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007258 |  | PASS | step 1: test_data/TD-TC-007258.step1.purchase.json; step 2: test_data/TD-TC-007258.step2.timeout-reversal.json; step 3: test_data/TD-TC-007258.step3.timeout-reversal.json; step 4: test_data/TD-TC-007258.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007259 |  | PASS | step 1: test_data/TD-TC-007259.step1.purchase.json; step 2: test_data/TD-TC-007259.step2.reversal.json; step 3: test_data/TD-TC-007259.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007260 |  | PASS | step 1: test_data/TD-TC-007260.step1.purchase.json; step 2: test_data/TD-TC-007260.step2.timeout-reversal.json; step 3: test_data/TD-TC-007260.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007261 |  | PASS | step 1: test_data/TD-TC-007261.step1.purchase.json; step 2: test_data/TD-TC-007261.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007263 |  | PASS | test_data/TD-TC-007263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007264 |  | PASS | test_data/TD-TC-007264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007266 |  | PASS | test_data/TD-TC-007266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007345 |  | PASS | test_data/TD-TC-007345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007346 |  | PASS | test_data/TD-TC-007346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007347 |  | PASS | test_data/TD-TC-007347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007349 |  | PASS | test_data/TD-TC-007349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007350 |  | PASS | test_data/TD-TC-007350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007351 |  | PASS | test_data/TD-TC-007351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007352 |  | PASS | test_data/TD-TC-007352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007353 |  | PASS | test_data/TD-TC-007353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007355 |  | PASS | test_data/TD-TC-007355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007356 |  | PASS | test_data/TD-TC-007356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007363 |  | PASS | test_data/TD-TC-007363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007364 |  | PASS | test_data/TD-TC-007364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007365 |  | PASS | test_data/TD-TC-007365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007366 |  | PASS | test_data/TD-TC-007366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007367 |  | PASS | test_data/TD-TC-007367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007368 |  | PASS | step 1: test_data/TD-TC-007368.step1.purchase.json; step 2: test_data/TD-TC-007368.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007369 |  | PASS | step 1: test_data/TD-TC-007369.step1.purchase.json; step 2: test_data/TD-TC-007369.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007370 |  | PASS | step 1: test_data/TD-TC-007370.step1.purchase.json; step 2: test_data/TD-TC-007370.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007371 |  | PASS | step 1: test_data/TD-TC-007371.step1.purchase.json; step 2: test_data/TD-TC-007371.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007372 |  | PASS | step 1: test_data/TD-TC-007372.step1.purchase.json; step 2: test_data/TD-TC-007372.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007373 |  | PASS | step 1: test_data/TD-TC-007373.step1.purchase.json; step 2: test_data/TD-TC-007373.step2.timeout-reversal.json; step 3: test_data/TD-TC-007373.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007374 |  | PASS | step 1: test_data/TD-TC-007374.step1.purchase.json; step 2: test_data/TD-TC-007374.step2.timeout-reversal.json; step 3: test_data/TD-TC-007374.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007375 |  | PASS | step 1: test_data/TD-TC-007375.step1.purchase.json; step 2: test_data/TD-TC-007375.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007376 |  | PASS | step 1: test_data/TD-TC-007376.step1.purchase.json; step 2: test_data/TD-TC-007376.step2.timeout-reversal.json; step 3: test_data/TD-TC-007376.step3.timeout-reversal.json; step 4: test_data/TD-TC-007376.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007377 |  | PASS | step 1: test_data/TD-TC-007377.step1.purchase.json; step 2: test_data/TD-TC-007377.step2.reversal.json; step 3: test_data/TD-TC-007377.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007378 |  | PASS | step 1: test_data/TD-TC-007378.step1.purchase.json; step 2: test_data/TD-TC-007378.step2.timeout-reversal.json; step 3: test_data/TD-TC-007378.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007379 |  | PASS | step 1: test_data/TD-TC-007379.step1.purchase.json; step 2: test_data/TD-TC-007379.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007381 |  | PASS | test_data/TD-TC-007381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007382 |  | PASS | test_data/TD-TC-007382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007384 |  | PASS | test_data/TD-TC-007384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007306 |  | PASS | test_data/TD-TC-007306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007307 |  | PASS | test_data/TD-TC-007307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007308 |  | PASS | test_data/TD-TC-007308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007310 |  | PASS | test_data/TD-TC-007310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007311 |  | PASS | test_data/TD-TC-007311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007312 |  | PASS | test_data/TD-TC-007312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007313 |  | PASS | test_data/TD-TC-007313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007314 |  | PASS | test_data/TD-TC-007314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007316 |  | PASS | test_data/TD-TC-007316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007317 |  | PASS | test_data/TD-TC-007317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007324 |  | PASS | test_data/TD-TC-007324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007325 |  | PASS | test_data/TD-TC-007325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007326 |  | PASS | test_data/TD-TC-007326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007327 |  | PASS | test_data/TD-TC-007327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007328 |  | PASS | step 1: test_data/TD-TC-007328.step1.purchase.json; step 2: test_data/TD-TC-007328.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007329 |  | PASS | step 1: test_data/TD-TC-007329.step1.purchase.json; step 2: test_data/TD-TC-007329.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007330 |  | PASS | step 1: test_data/TD-TC-007330.step1.purchase.json; step 2: test_data/TD-TC-007330.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007331 |  | PASS | step 1: test_data/TD-TC-007331.step1.purchase.json; step 2: test_data/TD-TC-007331.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007332 |  | PASS | step 1: test_data/TD-TC-007332.step1.purchase.json; step 2: test_data/TD-TC-007332.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007333 |  | PASS | step 1: test_data/TD-TC-007333.step1.purchase.json; step 2: test_data/TD-TC-007333.step2.timeout-reversal.json; step 3: test_data/TD-TC-007333.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007334 |  | PASS | step 1: test_data/TD-TC-007334.step1.purchase.json; step 2: test_data/TD-TC-007334.step2.timeout-reversal.json; step 3: test_data/TD-TC-007334.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007335 |  | PASS | step 1: test_data/TD-TC-007335.step1.purchase.json; step 2: test_data/TD-TC-007335.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007336 |  | PASS | step 1: test_data/TD-TC-007336.step1.purchase.json; step 2: test_data/TD-TC-007336.step2.timeout-reversal.json; step 3: test_data/TD-TC-007336.step3.timeout-reversal.json; step 4: test_data/TD-TC-007336.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007337 |  | PASS | step 1: test_data/TD-TC-007337.step1.purchase.json; step 2: test_data/TD-TC-007337.step2.reversal.json; step 3: test_data/TD-TC-007337.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007338 |  | PASS | step 1: test_data/TD-TC-007338.step1.purchase.json; step 2: test_data/TD-TC-007338.step2.timeout-reversal.json; step 3: test_data/TD-TC-007338.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007339 |  | PASS | step 1: test_data/TD-TC-007339.step1.purchase.json; step 2: test_data/TD-TC-007339.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007342 |  | PASS | test_data/TD-TC-007342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-007344 |  | PASS | test_data/TD-TC-007344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007095 |  | PASS | test_data/TD-TC-007095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007096 |  | PASS | test_data/TD-TC-007096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007097 |  | PASS | test_data/TD-TC-007097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007099 |  | PASS | test_data/TD-TC-007099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007100 |  | PASS | test_data/TD-TC-007100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007101 |  | PASS | test_data/TD-TC-007101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007102 |  | PASS | test_data/TD-TC-007102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007103 |  | PASS | test_data/TD-TC-007103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007105 |  | PASS | test_data/TD-TC-007105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007106 |  | PASS | test_data/TD-TC-007106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007113 |  | PASS | test_data/TD-TC-007113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007114 |  | PASS | test_data/TD-TC-007114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007115 |  | PASS | test_data/TD-TC-007115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007116 |  | PASS | test_data/TD-TC-007116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007117 |  | PASS | test_data/TD-TC-007117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007119 |  | PASS | test_data/TD-TC-007119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007120 |  | PASS | test_data/TD-TC-007120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007121 |  | PASS | test_data/TD-TC-007121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007122 |  | PASS | step 1: test_data/TD-TC-007122.step1.purchase.json; step 2: test_data/TD-TC-007122.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007123 |  | PASS | step 1: test_data/TD-TC-007123.step1.purchase.json; step 2: test_data/TD-TC-007123.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007124 |  | PASS | step 1: test_data/TD-TC-007124.step1.purchase.json; step 2: test_data/TD-TC-007124.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007125 |  | PASS | step 1: test_data/TD-TC-007125.step1.purchase.json; step 2: test_data/TD-TC-007125.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007126 |  | PASS | step 1: test_data/TD-TC-007126.step1.purchase.json; step 2: test_data/TD-TC-007126.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007127 |  | PASS | step 1: test_data/TD-TC-007127.step1.purchase.json; step 2: test_data/TD-TC-007127.step2.timeout-reversal.json; step 3: test_data/TD-TC-007127.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007128 |  | PASS | step 1: test_data/TD-TC-007128.step1.purchase.json; step 2: test_data/TD-TC-007128.step2.timeout-reversal.json; step 3: test_data/TD-TC-007128.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007129 |  | PASS | step 1: test_data/TD-TC-007129.step1.purchase.json; step 2: test_data/TD-TC-007129.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007130 |  | PASS | step 1: test_data/TD-TC-007130.step1.purchase.json; step 2: test_data/TD-TC-007130.step2.timeout-reversal.json; step 3: test_data/TD-TC-007130.step3.timeout-reversal.json; step 4: test_data/TD-TC-007130.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007131 |  | PASS | step 1: test_data/TD-TC-007131.step1.purchase.json; step 2: test_data/TD-TC-007131.step2.reversal.json; step 3: test_data/TD-TC-007131.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007132 |  | PASS | step 1: test_data/TD-TC-007132.step1.purchase.json; step 2: test_data/TD-TC-007132.step2.timeout-reversal.json; step 3: test_data/TD-TC-007132.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007133 |  | PASS | step 1: test_data/TD-TC-007133.step1.purchase.json; step 2: test_data/TD-TC-007133.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007136 |  | PASS | test_data/TD-TC-007136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007138 |  | PASS | test_data/TD-TC-007138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007139 |  | PASS | test_data/TD-TC-007139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007146 |  | PASS | test_data/TD-TC-007146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007147 |  | PASS | test_data/TD-TC-007147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007148 |  | PASS | test_data/TD-TC-007148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007583 |  | PASS | test_data/TD-TC-007583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007149 |  | PASS | test_data/TD-TC-007149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007150 |  | PASS | test_data/TD-TC-007150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007151 |  | PASS | test_data/TD-TC-007151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007153 |  | PASS | test_data/TD-TC-007153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007154 |  | PASS | test_data/TD-TC-007154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007155 |  | PASS | test_data/TD-TC-007155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007156 |  | PASS | test_data/TD-TC-007156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007157 |  | PASS | test_data/TD-TC-007157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007159 |  | PASS | test_data/TD-TC-007159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007160 |  | PASS | test_data/TD-TC-007160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007167 |  | PASS | test_data/TD-TC-007167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007168 |  | PASS | test_data/TD-TC-007168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007169 |  | PASS | test_data/TD-TC-007169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007171 |  | PASS | test_data/TD-TC-007171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007172 |  | PASS | step 1: test_data/TD-TC-007172.step1.purchase.json; step 2: test_data/TD-TC-007172.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007173 |  | PASS | step 1: test_data/TD-TC-007173.step1.purchase.json; step 2: test_data/TD-TC-007173.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007174 |  | PASS | step 1: test_data/TD-TC-007174.step1.purchase.json; step 2: test_data/TD-TC-007174.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007175 |  | PASS | step 1: test_data/TD-TC-007175.step1.purchase.json; step 2: test_data/TD-TC-007175.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007176 |  | PASS | step 1: test_data/TD-TC-007176.step1.purchase.json; step 2: test_data/TD-TC-007176.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007177 |  | PASS | step 1: test_data/TD-TC-007177.step1.purchase.json; step 2: test_data/TD-TC-007177.step2.timeout-reversal.json; step 3: test_data/TD-TC-007177.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007178 |  | PASS | step 1: test_data/TD-TC-007178.step1.purchase.json; step 2: test_data/TD-TC-007178.step2.timeout-reversal.json; step 3: test_data/TD-TC-007178.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007179 |  | PASS | step 1: test_data/TD-TC-007179.step1.purchase.json; step 2: test_data/TD-TC-007179.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007180 |  | PASS | step 1: test_data/TD-TC-007180.step1.purchase.json; step 2: test_data/TD-TC-007180.step2.timeout-reversal.json; step 3: test_data/TD-TC-007180.step3.timeout-reversal.json; step 4: test_data/TD-TC-007180.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007181 |  | PASS | step 1: test_data/TD-TC-007181.step1.purchase.json; step 2: test_data/TD-TC-007181.step2.reversal.json; step 3: test_data/TD-TC-007181.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007182 |  | PASS | step 1: test_data/TD-TC-007182.step1.purchase.json; step 2: test_data/TD-TC-007182.step2.timeout-reversal.json; step 3: test_data/TD-TC-007182.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007183 |  | PASS | step 1: test_data/TD-TC-007183.step1.purchase.json; step 2: test_data/TD-TC-007183.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007186 |  | PASS | test_data/TD-TC-007186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007188 |  | PASS | test_data/TD-TC-007188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007267 |  | PASS | test_data/TD-TC-007267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007268 |  | PASS | test_data/TD-TC-007268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007269 |  | PASS | test_data/TD-TC-007269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007271 |  | PASS | test_data/TD-TC-007271.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007272 |  | PASS | test_data/TD-TC-007272.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007273 |  | PASS | test_data/TD-TC-007273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007274 |  | PASS | test_data/TD-TC-007274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007275 |  | PASS | test_data/TD-TC-007275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007277 |  | PASS | test_data/TD-TC-007277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007278 |  | PASS | test_data/TD-TC-007278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007285 |  | PASS | test_data/TD-TC-007285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007286 |  | PASS | test_data/TD-TC-007286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007287 |  | PASS | test_data/TD-TC-007287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007288 |  | PASS | test_data/TD-TC-007288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007289 |  | PASS | step 1: test_data/TD-TC-007289.step1.purchase.json; step 2: test_data/TD-TC-007289.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007290 |  | PASS | step 1: test_data/TD-TC-007290.step1.purchase.json; step 2: test_data/TD-TC-007290.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007291 |  | PASS | step 1: test_data/TD-TC-007291.step1.purchase.json; step 2: test_data/TD-TC-007291.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007292 |  | PASS | step 1: test_data/TD-TC-007292.step1.purchase.json; step 2: test_data/TD-TC-007292.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007293 |  | PASS | step 1: test_data/TD-TC-007293.step1.purchase.json; step 2: test_data/TD-TC-007293.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007294 |  | PASS | step 1: test_data/TD-TC-007294.step1.purchase.json; step 2: test_data/TD-TC-007294.step2.timeout-reversal.json; step 3: test_data/TD-TC-007294.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007295 |  | PASS | step 1: test_data/TD-TC-007295.step1.purchase.json; step 2: test_data/TD-TC-007295.step2.timeout-reversal.json; step 3: test_data/TD-TC-007295.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007296 |  | PASS | step 1: test_data/TD-TC-007296.step1.purchase.json; step 2: test_data/TD-TC-007296.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007297 |  | PASS | step 1: test_data/TD-TC-007297.step1.purchase.json; step 2: test_data/TD-TC-007297.step2.timeout-reversal.json; step 3: test_data/TD-TC-007297.step3.timeout-reversal.json; step 4: test_data/TD-TC-007297.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007298 |  | PASS | step 1: test_data/TD-TC-007298.step1.purchase.json; step 2: test_data/TD-TC-007298.step2.reversal.json; step 3: test_data/TD-TC-007298.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007299 |  | PASS | step 1: test_data/TD-TC-007299.step1.purchase.json; step 2: test_data/TD-TC-007299.step2.timeout-reversal.json; step 3: test_data/TD-TC-007299.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007300 |  | PASS | step 1: test_data/TD-TC-007300.step1.purchase.json; step 2: test_data/TD-TC-007300.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007302 |  | PASS | test_data/TD-TC-007302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007303 |  | PASS | test_data/TD-TC-007303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007305 |  | PASS | test_data/TD-TC-007305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007189 |  | PASS | test_data/TD-TC-007189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007190 |  | PASS | test_data/TD-TC-007190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007191 |  | PASS | test_data/TD-TC-007191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007193 |  | PASS | test_data/TD-TC-007193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007194 |  | PASS | test_data/TD-TC-007194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007195 |  | PASS | test_data/TD-TC-007195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007196 |  | PASS | test_data/TD-TC-007196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007197 |  | PASS | test_data/TD-TC-007197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007199 |  | PASS | test_data/TD-TC-007199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007200 |  | PASS | test_data/TD-TC-007200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007207 |  | PASS | test_data/TD-TC-007207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007208 |  | PASS | test_data/TD-TC-007208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007209 |  | PASS | test_data/TD-TC-007209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007210 |  | PASS | test_data/TD-TC-007210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007211 |  | PASS | step 1: test_data/TD-TC-007211.step1.purchase.json; step 2: test_data/TD-TC-007211.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007212 |  | PASS | step 1: test_data/TD-TC-007212.step1.purchase.json; step 2: test_data/TD-TC-007212.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007213 |  | PASS | step 1: test_data/TD-TC-007213.step1.purchase.json; step 2: test_data/TD-TC-007213.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007214 |  | PASS | step 1: test_data/TD-TC-007214.step1.purchase.json; step 2: test_data/TD-TC-007214.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007215 |  | PASS | step 1: test_data/TD-TC-007215.step1.purchase.json; step 2: test_data/TD-TC-007215.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007216 |  | PASS | step 1: test_data/TD-TC-007216.step1.purchase.json; step 2: test_data/TD-TC-007216.step2.timeout-reversal.json; step 3: test_data/TD-TC-007216.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007217 |  | PASS | step 1: test_data/TD-TC-007217.step1.purchase.json; step 2: test_data/TD-TC-007217.step2.timeout-reversal.json; step 3: test_data/TD-TC-007217.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007218 |  | PASS | step 1: test_data/TD-TC-007218.step1.purchase.json; step 2: test_data/TD-TC-007218.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007219 |  | PASS | step 1: test_data/TD-TC-007219.step1.purchase.json; step 2: test_data/TD-TC-007219.step2.timeout-reversal.json; step 3: test_data/TD-TC-007219.step3.timeout-reversal.json; step 4: test_data/TD-TC-007219.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007220 |  | PASS | step 1: test_data/TD-TC-007220.step1.purchase.json; step 2: test_data/TD-TC-007220.step2.reversal.json; step 3: test_data/TD-TC-007220.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007221 |  | PASS | step 1: test_data/TD-TC-007221.step1.purchase.json; step 2: test_data/TD-TC-007221.step2.timeout-reversal.json; step 3: test_data/TD-TC-007221.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007222 |  | PASS | step 1: test_data/TD-TC-007222.step1.purchase.json; step 2: test_data/TD-TC-007222.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007225 |  | PASS | test_data/TD-TC-007225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007227 |  | PASS | test_data/TD-TC-007227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007524 |  | PASS | test_data/TD-TC-007524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007525 |  | PASS | test_data/TD-TC-007525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007526 |  | PASS | test_data/TD-TC-007526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007527 |  | PASS | step 1: test_data/TD-TC-007527.step1.return.json; step 2: test_data/TD-TC-007527.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007528 |  | PASS | step 1: test_data/TD-TC-007528.step1.return.json; step 2: test_data/TD-TC-007528.step2.void-return.json; step 3: test_data/TD-TC-007528.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007529 |  | PASS | step 1: test_data/TD-TC-007529.step1.return.json; step 2: test_data/TD-TC-007529.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007530 |  | PASS | test_data/TD-TC-007530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007538 |  | PASS | test_data/TD-TC-007538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007539 |  | PASS | test_data/TD-TC-007539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007540 |  | PASS | test_data/TD-TC-007540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007541 |  | PASS | step 1: test_data/TD-TC-007541.step1.return.json; step 2: test_data/TD-TC-007541.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007542 |  | PASS | step 1: test_data/TD-TC-007542.step1.return.json; step 2: test_data/TD-TC-007542.step2.void-return.json; step 3: test_data/TD-TC-007542.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007543 |  | PASS | step 1: test_data/TD-TC-007543.step1.return.json; step 2: test_data/TD-TC-007543.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-007544 |  | PASS | test_data/TD-TC-007544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007500 |  | PASS | test_data/TD-TC-007500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007501 |  | PASS | test_data/TD-TC-007501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007502 |  | PASS | test_data/TD-TC-007502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007503 |  | PASS | step 1: test_data/TD-TC-007503.step1.return.json; step 2: test_data/TD-TC-007503.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007504 |  | PASS | step 1: test_data/TD-TC-007504.step1.return.json; step 2: test_data/TD-TC-007504.step2.void-return.json; step 3: test_data/TD-TC-007504.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007505 |  | PASS | step 1: test_data/TD-TC-007505.step1.return.json; step 2: test_data/TD-TC-007505.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007506 |  | PASS | test_data/TD-TC-007506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007508 |  | PASS | test_data/TD-TC-007508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-007580 |  | PASS | test_data/TD-TC-007580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007509 |  | PASS | test_data/TD-TC-007509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007510 |  | PASS | test_data/TD-TC-007510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007511 |  | PASS | test_data/TD-TC-007511.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007512 |  | PASS | step 1: test_data/TD-TC-007512.step1.return.json; step 2: test_data/TD-TC-007512.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007513 |  | PASS | step 1: test_data/TD-TC-007513.step1.return.json; step 2: test_data/TD-TC-007513.step2.void-return.json; step 3: test_data/TD-TC-007513.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007514 |  | PASS | step 1: test_data/TD-TC-007514.step1.return.json; step 2: test_data/TD-TC-007514.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007515 |  | PASS | test_data/TD-TC-007515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-007581 |  | PASS | test_data/TD-TC-007581.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007531 |  | PASS | test_data/TD-TC-007531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007532 |  | PASS | test_data/TD-TC-007532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007533 |  | PASS | test_data/TD-TC-007533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007534 |  | PASS | step 1: test_data/TD-TC-007534.step1.return.json; step 2: test_data/TD-TC-007534.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007535 |  | PASS | step 1: test_data/TD-TC-007535.step1.return.json; step 2: test_data/TD-TC-007535.step2.void-return.json; step 3: test_data/TD-TC-007535.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007536 |  | PASS | step 1: test_data/TD-TC-007536.step1.return.json; step 2: test_data/TD-TC-007536.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-007537 |  | PASS | test_data/TD-TC-007537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007517 |  | PASS | test_data/TD-TC-007517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007518 |  | PASS | test_data/TD-TC-007518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007519 |  | PASS | test_data/TD-TC-007519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007520 |  | PASS | step 1: test_data/TD-TC-007520.step1.return.json; step 2: test_data/TD-TC-007520.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007521 |  | PASS | step 1: test_data/TD-TC-007521.step1.return.json; step 2: test_data/TD-TC-007521.step2.void-return.json; step 3: test_data/TD-TC-007521.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-007522 |  | PASS | step 1: test_data/TD-TC-007522.step1.return.json; step 2: test_data/TD-TC-007522.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9C39031F | BUYPASS ATL105 Accel Debit | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-9C39031F — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Accel Debit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007446** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007446.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007447** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007447.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007448** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007448.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007449** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007449.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007450** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007450.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007450.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007450.step2.cancellation.json`
  - **TC-007451** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007451.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007451.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007451.step2.completion.json`
  - **TC-007452** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007452.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007452.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007452.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-007452.step3.reversal.json`
  - **TC-007453** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007453.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007453.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007453.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007453.step3.timeout-reversal.json`
  - **TC-007454** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007454.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007454.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007454.step2.completion.json`
  - **TC-007455** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007455.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007455.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007455.step2.completion.json`
  - **TC-007456** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007456.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007456.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007456.step2.cancellation.json`
  - **TC-007457** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007457.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007457.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-007457.step2.split-tender.json`
  - **TC-007458** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007458.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007458.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007458.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-007458.step3.cancellation.json`
  - **TC-007459** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007459.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007459.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007459.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007459.step3.totals.json`
  - **TC-007460** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007460.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007460.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007460.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007460.step3.totals.json`
  - **TC-007461** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007461.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007461.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007461.step2.totals.json`
  - **TC-007462** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007462.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007462.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007462.step2.completion.json`
  - **TC-007463** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe — TC-007463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007463.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007482** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007482.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007483** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007483.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007484** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007484.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007485** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007485.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007486** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007486.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007486.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007486.step2.cancellation.json`
  - **TC-007487** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007487.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007487.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007487.step2.completion.json`
  - **TC-007488** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007488.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007488.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007488.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-007488.step3.reversal.json`
  - **TC-007489** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007489.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007489.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007489.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007489.step3.timeout-reversal.json`
  - **TC-007490** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007490.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007490.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007490.step2.completion.json`
  - **TC-007491** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007491.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007491.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007491.step2.completion.json`
  - **TC-007492** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007492.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007492.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007492.step2.cancellation.json`
  - **TC-007493** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007493.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007493.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-007493.step2.split-tender.json`
  - **TC-007494** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007494.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007494.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007494.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-007494.step3.cancellation.json`
  - **TC-007495** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007495.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007495.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007495.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007495.step3.totals.json`
  - **TC-007496** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007496.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007496.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007496.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007496.step3.totals.json`
  - **TC-007497** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007497.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007497.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007497.step2.totals.json`
  - **TC-007498** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007498.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007498.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007498.step2.completion.json`
  - **TC-007499** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device — TC-007499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007499.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007385** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007385.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007386** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007386.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007387** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007387.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007388** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007388.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007389** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007389.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007389.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007389.step2.cancellation.json`
  - **TC-007390** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007390.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007390.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007390.step2.completion.json`
  - **TC-007391** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007391.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007391.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007391.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-007391.step3.reversal.json`
  - **TC-007392** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007392.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007392.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007392.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007392.step3.timeout-reversal.json`
  - **TC-007393** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007393.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007393.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007393.step2.completion.json`
  - **TC-007394** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007394.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007394.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007394.step2.completion.json`
  - **TC-007395** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007395.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007395.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007395.step2.cancellation.json`
  - **TC-007396** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007396.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007396.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-007396.step2.split-tender.json`
  - **TC-007397** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007397.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007397.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007397.step2.completion.json`
  - **TC-007398** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007398.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007398.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007398.step2.completion.json`
  - **TC-007399** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007399.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007399.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007399.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-007399.step3.cancellation.json`
  - **TC-007400** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007400.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007400.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007400.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007400.step3.totals.json`
  - **TC-007401** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007401.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007401.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007401.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007401.step3.totals.json`
  - **TC-007402** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007402.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007402.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007402.step2.totals.json`
  - **TC-007403** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007403.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007404** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007404.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007404.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007404.step2.completion.json`
  - **TC-007406** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007406.json` — 4 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007586** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip — TC-007586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007586.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007407** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007407.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007408** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007408.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007409** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007409.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007410** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007410.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007411** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007411.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007411.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007411.step2.cancellation.json`
  - **TC-007412** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007412.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007412.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007412.step2.completion.json`
  - **TC-007413** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007413.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007413.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007413.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-007413.step3.reversal.json`
  - **TC-007414** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007414.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007414.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007414.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007414.step3.timeout-reversal.json`
  - **TC-007415** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007415.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007415.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007415.step2.completion.json`
  - **TC-007416** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007416.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007416.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007416.step2.completion.json`
  - **TC-007417** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007417.step1.auth-only.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007417.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007417.step2.cancellation.json`
  - **TC-007418** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007418.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007418.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-007418.step2.split-tender.json`
  - **TC-007419** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007419.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007419.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007419.step2.completion.json`
  - **TC-007420** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007420.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007420.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007420.step2.completion.json`
  - **TC-007421** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007421.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007421.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007421.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-007421.step3.cancellation.json`
  - **TC-007422** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007422.step1.auth-only.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007422.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007422.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007422.step3.totals.json`
  - **TC-007423** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007423.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007423.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007423.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007423.step3.totals.json`
  - **TC-007424** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007424.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007424.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007424.step2.totals.json`
  - **TC-007425** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007425.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007426** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007426.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007426.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007426.step2.completion.json`
  - **TC-007578** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007578.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-007584** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip — TC-007584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007584.json` — 4 segments, 34 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007464** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007464.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007465** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007465.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007466** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007466.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007467** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007467.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007468** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007468.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007468.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007468.step2.cancellation.json`
  - **TC-007469** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007469.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007469.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007469.step2.completion.json`
  - **TC-007470** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007470.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007470.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007470.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-007470.step3.reversal.json`
  - **TC-007471** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007471.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007471.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007471.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007471.step3.timeout-reversal.json`
  - **TC-007472** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007472.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007472.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007472.step2.completion.json`
  - **TC-007473** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007473.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007473.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007473.step2.completion.json`
  - **TC-007474** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007474.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007474.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007474.step2.cancellation.json`
  - **TC-007475** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007475.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007475.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-007475.step2.split-tender.json`
  - **TC-007476** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007476.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007476.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007476.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-007476.step3.cancellation.json`
  - **TC-007477** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007477.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007477.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007477.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007477.step3.totals.json`
  - **TC-007478** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007478.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007478.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007478.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007478.step3.totals.json`
  - **TC-007479** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007479.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007479.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007479.step2.totals.json`
  - **TC-007480** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007480.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007480.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007480.step2.completion.json`
  - **TC-007481** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback — TC-007481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007481.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007428** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007428.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007429** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007429.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007430** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007430.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007431** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007431.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007432** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007432.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007432.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007432.step2.cancellation.json`
  - **TC-007433** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007433.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007433.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007433.step2.completion.json`
  - **TC-007434** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007434.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007434.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007434.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-007434.step3.reversal.json`
  - **TC-007435** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007435.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007435.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007435.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007435.step3.timeout-reversal.json`
  - **TC-007436** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007436.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007436.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007436.step2.completion.json`
  - **TC-007437** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007437.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007437.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007437.step2.completion.json`
  - **TC-007438** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007438.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007438.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007438.step2.cancellation.json`
  - **TC-007439** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007439.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007439.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-007439.step2.split-tender.json`
  - **TC-007440** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007440.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007440.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007440.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-007440.step3.cancellation.json`
  - **TC-007441** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007441.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007441.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-007441.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007441.step3.totals.json`
  - **TC-007442** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007442.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007442.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007442.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007442.step3.totals.json`
  - **TC-007443** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007443.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007443.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007443.step2.totals.json`
  - **TC-007444** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe — TC-007444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007444.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-007444.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-007444.step2.completion.json`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007563** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe — TC-007563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007563.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007564** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe — TC-007564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007564.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007565** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe — TC-007565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007565.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007566** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe — TC-007566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007566.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007566.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007566.step2.totals.json`
  - **TC-007567** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe — TC-007567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007567.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007573** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-007573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007573.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007574** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-007574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007574.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007575** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-007575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007575.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007576** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-007576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007576.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007576.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007576.step2.totals.json`
  - **TC-007577** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-007577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007577.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007545** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007545.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007546** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007546.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007547** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007547.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007548** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007548.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007548.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007548.step2.totals.json`
  - **TC-007549** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007549.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007551** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007551.json` — 4 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007579** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007579.json` — 4 segments, 31 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007582** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip — TC-007582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007582.json` — 4 segments, 32 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007552** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip — TC-007552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007552.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007553** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip — TC-007553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007553.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007554** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip — TC-007554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007554.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007555** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip — TC-007555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007555.step1.balance-inquiry.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007555.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007555.step2.totals.json`
  - **TC-007556** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip — TC-007556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007556.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007585** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip — TC-007585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007585.json` — 4 segments, 33 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007568** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback — TC-007568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007568.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007569** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback — TC-007569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007569.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007570** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback — TC-007570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007570.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007571** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback — TC-007571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007571.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007571.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007571.step2.totals.json`
  - **TC-007572** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback — TC-007572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007572.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007558** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe — TC-007558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007558.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007559** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe — TC-007559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007559.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007560** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe — TC-007560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007560.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-007561** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe — TC-007561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007561.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-007561.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007561.step2.totals.json`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007228** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007228.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007229** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007229.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007230** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007230.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007232** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007232.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007233** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007233.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007234** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007234.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007235** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007235.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007236** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007236.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007238** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007238.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007239** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007239.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007246** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007246.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007247** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007247.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007248** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007248.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007249** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007249.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007250** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007250.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007250.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007250.step2.reversal.json`
  - **TC-007251** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007251.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007251.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007251.step2.timeout-reversal.json`
  - **TC-007252** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007252.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007252.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007252.step2.void.json`
  - **TC-007253** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007253.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007253.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007253.step2.timeout-reversal.json`
  - **TC-007254** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007254.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007254.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007254.step2.split-tender.json`
  - **TC-007255** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007255.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007255.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007255.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007255.step3.timeout-reversal.json`
  - **TC-007256** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007256.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007256.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007256.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007256.step3.purchase.json`
  - **TC-007257** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007257.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007257.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007257.step2.timeout-reversal.json`
  - **TC-007258** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007258.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007258.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007258.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007258.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007258.step4.timeout-reversal.json`
  - **TC-007259** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007259.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007259.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007259.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007259.step3.totals.json`
  - **TC-007260** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007260.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007260.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007260.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007260.step3.totals.json`
  - **TC-007261** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007261.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007261.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007261.step2.totals.json`
  - **TC-007263** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007263.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007264** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007264.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007266** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe — TC-007266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007266.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007345** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007345.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007346** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007346.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007347** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007347.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007349** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007349.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007350** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007350.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007351** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007351.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007352** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007352.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007353** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007353.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007355** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007355.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007356** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007356.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007363** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007363.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007364** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007364.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007365** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007365.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007366** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007366.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007367** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007367.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007368** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007368.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007368.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007368.step2.reversal.json`
  - **TC-007369** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007369.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007369.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007369.step2.timeout-reversal.json`
  - **TC-007370** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007370.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007370.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007370.step2.void.json`
  - **TC-007371** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007371.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007371.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007371.step2.timeout-reversal.json`
  - **TC-007372** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007372.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007372.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007372.step2.split-tender.json`
  - **TC-007373** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007373.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007373.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007373.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007373.step3.timeout-reversal.json`
  - **TC-007374** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007374.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007374.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007374.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007374.step3.purchase.json`
  - **TC-007375** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007375.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007375.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007375.step2.timeout-reversal.json`
  - **TC-007376** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007376.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007376.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007376.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007376.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007376.step4.timeout-reversal.json`
  - **TC-007377** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007377.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007377.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007377.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007377.step3.totals.json`
  - **TC-007378** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007378.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007378.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007378.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007378.step3.totals.json`
  - **TC-007379** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007379.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007379.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007379.step2.totals.json`
  - **TC-007381** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007381.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007382** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007382.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007384** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-007384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007384.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007306** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007306.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007307** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007307.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007308** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007308.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007310** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007310.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007311** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007311.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007312** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007312.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007313** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007313.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007314** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007314.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007316** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007316.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007317** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007317.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007324** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007324.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007325** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007325.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007326** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007326.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007327** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007327.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007328** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007328.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007328.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007328.step2.reversal.json`
  - **TC-007329** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007329.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007329.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007329.step2.timeout-reversal.json`
  - **TC-007330** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007330.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007330.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007330.step2.void.json`
  - **TC-007331** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007331.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007331.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007331.step2.timeout-reversal.json`
  - **TC-007332** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007332.step1.purchase.json` — 3 segments, 71 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007332.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007332.step2.split-tender.json`
  - **TC-007333** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007333.step1.purchase.json` — 3 segments, 108 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007333.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007333.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007333.step3.timeout-reversal.json`
  - **TC-007334** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007334.step1.purchase.json` — 3 segments, 108 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007334.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007334.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007334.step3.purchase.json`
  - **TC-007335** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007335.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007335.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007335.step2.timeout-reversal.json`
  - **TC-007336** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007336.step1.purchase.json` — 3 segments, 144 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007336.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007336.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007336.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007336.step4.timeout-reversal.json`
  - **TC-007337** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007337.step1.purchase.json` — 4 segments, 86 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007337.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007337.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007337.step3.totals.json`
  - **TC-007338** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007338.step1.purchase.json` — 4 segments, 86 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007338.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007338.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007338.step3.totals.json`
  - **TC-007339** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007339.step1.purchase.json` — 4 segments, 53 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007339.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007339.step2.totals.json`
  - **TC-007342** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007342.json` — 3 segments, 39 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007344** — BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File — TC-007344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007344.json` — 3 segments, 39 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007095** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007095.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007096** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007096.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007097** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007097.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007099** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007099.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007100** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007100.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007101** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007101.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007102** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007102.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007103** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007103.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007105** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007105.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007106** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007106.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007113** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007113.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007114** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007114.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007115** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007115.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007116** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007116.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007117** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007117.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007119** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007119.json` — 4 segments, 42 elements (17 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007120** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007120.json` — 4 segments, 39 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007121** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007121.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007122** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007122.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007122.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007122.step2.reversal.json`
  - **TC-007123** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007123.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007123.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007123.step2.timeout-reversal.json`
  - **TC-007124** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007124.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007124.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007124.step2.void.json`
  - **TC-007125** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007125.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007125.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007125.step2.timeout-reversal.json`
  - **TC-007126** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007126.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007126.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007126.step2.split-tender.json`
  - **TC-007127** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007127.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007127.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007127.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007127.step3.timeout-reversal.json`
  - **TC-007128** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007128.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007128.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007128.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007128.step3.purchase.json`
  - **TC-007129** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007129.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007129.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007129.step2.timeout-reversal.json`
  - **TC-007130** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007130.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007130.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007130.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007130.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007130.step4.timeout-reversal.json`
  - **TC-007131** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007131.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007131.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007131.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007131.step3.totals.json`
  - **TC-007132** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007132.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007132.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007132.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007132.step3.totals.json`
  - **TC-007133** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007133.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007133.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007133.step2.totals.json`
  - **TC-007136** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007136.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007138** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007138.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007139** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007139.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007146** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007146.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007147** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007147.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007148** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007148.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007583** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip — TC-007583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007583.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007149** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007149.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007150** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007150.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007151** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007151.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007153** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007153.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007154** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007154.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007155** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007155.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007156** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007156.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007157** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007157.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007159** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007159.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007160** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007160.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007167** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007167.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007168** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007168.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007169** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007169.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007171** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007171.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007172** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007172.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007172.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007172.step2.reversal.json`
  - **TC-007173** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007173.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007173.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007173.step2.timeout-reversal.json`
  - **TC-007174** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007174.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007174.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007174.step2.void.json`
  - **TC-007175** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007175.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007175.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007175.step2.timeout-reversal.json`
  - **TC-007176** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007176.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007176.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007176.step2.split-tender.json`
  - **TC-007177** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007177.step1.purchase.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007177.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007177.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007177.step3.timeout-reversal.json`
  - **TC-007178** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007178.step1.purchase.json` — 4 segments, 105 elements (37 provisional, 11 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007178.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007178.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007178.step3.purchase.json`
  - **TC-007179** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007179.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007179.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007179.step2.timeout-reversal.json`
  - **TC-007180** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007180.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007180.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007180.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007180.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007180.step4.timeout-reversal.json`
  - **TC-007181** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007181.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007181.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007181.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007181.step3.totals.json`
  - **TC-007182** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007182.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007182.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007182.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007182.step3.totals.json`
  - **TC-007183** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007183.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007183.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007183.step2.totals.json`
  - **TC-007186** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007186.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007188** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip — TC-007188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007188.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007267** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007267.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007268** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007268.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007269** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007269.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007271** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007271.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007272** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007272.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007273** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007273.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007274** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007274.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007275** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007275.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007277** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007277.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007278** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007278.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007285** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007285.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007286** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007286.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007287** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007287.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007288** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007288.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007289** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007289.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007289.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007289.step2.reversal.json`
  - **TC-007290** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007290.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007290.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007290.step2.timeout-reversal.json`
  - **TC-007291** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007291.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007291.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007291.step2.void.json`
  - **TC-007292** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007292.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007292.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007292.step2.timeout-reversal.json`
  - **TC-007293** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007293.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007293.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007293.step2.split-tender.json`
  - **TC-007294** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007294.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007294.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007294.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007294.step3.timeout-reversal.json`
  - **TC-007295** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007295.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007295.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007295.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007295.step3.purchase.json`
  - **TC-007296** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007296.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007296.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007296.step2.timeout-reversal.json`
  - **TC-007297** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007297.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007297.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007297.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007297.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007297.step4.timeout-reversal.json`
  - **TC-007298** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007298.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007298.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007298.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007298.step3.totals.json`
  - **TC-007299** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007299.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007299.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007299.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007299.step3.totals.json`
  - **TC-007300** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007300.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007300.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007300.step2.totals.json`
  - **TC-007302** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007302.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007303** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007303.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007305** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback — TC-007305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007305.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007189** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007189.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007190** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007190.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007191** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007191.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007193** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007193.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007194** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007194.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007195** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007195.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007196** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007196.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007197** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007197.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007199** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007199.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007200** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007200.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007207** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007207.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007208** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007208.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007209** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007209.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007210** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007210.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007211** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007211.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007211.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007211.step2.reversal.json`
  - **TC-007212** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007212.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007212.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007212.step2.timeout-reversal.json`
  - **TC-007213** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007213.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007213.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007213.step2.void.json`
  - **TC-007214** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007214.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007214.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007214.step2.timeout-reversal.json`
  - **TC-007215** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007215.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007215.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007215.step2.split-tender.json`
  - **TC-007216** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007216.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007216.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007216.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007216.step3.timeout-reversal.json`
  - **TC-007217** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007217.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007217.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007217.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-007217.step3.purchase.json`
  - **TC-007218** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007218.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007218.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007218.step2.timeout-reversal.json`
  - **TC-007219** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007219.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007219.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007219.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007219.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007219.step4.timeout-reversal.json`
  - **TC-007220** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007220.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007220.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007220.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007220.step3.totals.json`
  - **TC-007221** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007221.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007221.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007221.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007221.step3.totals.json`
  - **TC-007222** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007222.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007222.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007222.step2.totals.json`
  - **TC-007225** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007225.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007227** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe — TC-007227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007227.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007524** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007524.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007525** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007525.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007526** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007526.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007527** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007527.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007527.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007527.step2.void-return.json`
  - **TC-007528** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007528.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007528.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007528.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007528.step3.totals.json`
  - **TC-007529** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007529.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007529.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007529.step2.totals.json`
  - **TC-007530** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe — TC-007530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007530.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007538** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007538.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007539** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007539.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007540** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007540.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007541** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007541.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007541.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007541.step2.void-return.json`
  - **TC-007542** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007542.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007542.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007542.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007542.step3.totals.json`
  - **TC-007543** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007543.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007543.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007543.step2.totals.json`
  - **TC-007544** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device — TC-007544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007544.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007500** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007500.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007501** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007501.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007502** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007502.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007503** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007503.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007503.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007503.step2.void-return.json`
  - **TC-007504** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007504.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007504.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007504.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007504.step3.totals.json`
  - **TC-007505** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007505.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007505.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007505.step2.totals.json`
  - **TC-007506** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007506.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007508** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007508.json` — 4 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007580** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip — TC-007580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007580.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007509** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007509.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007510** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007510.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007511** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007511.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007512** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007512.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007512.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007512.step2.void-return.json`
  - **TC-007513** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007513.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007513.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007513.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007513.step3.totals.json`
  - **TC-007514** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007514.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007514.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007514.step2.totals.json`
  - **TC-007515** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007515.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007581** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip — TC-007581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007581.json` — 4 segments, 33 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007531** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007531.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007532** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007532.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007533** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007533.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007534** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007534.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007534.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007534.step2.void-return.json`
  - **TC-007535** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007535.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007535.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007535.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007535.step3.totals.json`
  - **TC-007536** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007536.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007536.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007536.step2.totals.json`
  - **TC-007537** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback — TC-007537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007537.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007517** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe — TC-007517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007517.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007518** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe — TC-007518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007518.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007519** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe — TC-007519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007519.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007520** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe — TC-007520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007520.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007520.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007520.step2.void-return.json`
  - **TC-007521** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe — TC-007521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007521.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007521.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-007521.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007521.step3.totals.json`
  - **TC-007522** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe — TC-007522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007522.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-007522.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007522.step2.totals.json`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
