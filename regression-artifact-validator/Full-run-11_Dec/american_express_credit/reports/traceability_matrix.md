# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-ade66e249a` · Filter `full-atl105` · Selection `{"network": ["AMERICAN_EXPRESS"], "platform": ["BUYPASS"], "program": ["CREDIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T11:46:42.409550+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T11:46:45.408616+00:00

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
| Total scenarios / test cases | 231 / 587 |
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
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000401 |  | PASS | test_data/TD-TC-000401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000402 |  | PASS | test_data/TD-TC-000402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000403 |  | PASS | step 1: test_data/TD-TC-000403.step1.auth-only.json; step 2: test_data/TD-TC-000403.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000404 |  | PASS | step 1: test_data/TD-TC-000404.step1.auth-only.json; step 2: test_data/TD-TC-000404.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000405 |  | PASS | step 1: test_data/TD-TC-000405.step1.auth-only.json; step 2: test_data/TD-TC-000405.step2.completion.json; step 3: test_data/TD-TC-000405.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000406 |  | PASS | step 1: test_data/TD-TC-000406.step1.auth-only.json; step 2: test_data/TD-TC-000406.step2.completion.json; step 3: test_data/TD-TC-000406.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000407 |  | PASS | step 1: test_data/TD-TC-000407.step1.auth-only.json; step 2: test_data/TD-TC-000407.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000408 |  | PASS | step 1: test_data/TD-TC-000408.step1.auth-only.json; step 2: test_data/TD-TC-000408.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000409 |  | PASS | step 1: test_data/TD-TC-000409.step1.auth-only.json; step 2: test_data/TD-TC-000409.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000410 |  | PASS | step 1: test_data/TD-TC-000410.step1.auth-only.json; step 2: test_data/TD-TC-000410.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000411 |  | PASS | step 1: test_data/TD-TC-000411.step1.auth-only.json; step 2: test_data/TD-TC-000411.step2.cancellation.json; step 3: test_data/TD-TC-000411.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000412 |  | PASS | step 1: test_data/TD-TC-000412.step1.auth-only.json; step 2: test_data/TD-TC-000412.step2.cancellation.json; step 3: test_data/TD-TC-000412.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000413 |  | PASS | step 1: test_data/TD-TC-000413.step1.auth-only.json; step 2: test_data/TD-TC-000413.step2.completion.json; step 3: test_data/TD-TC-000413.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000414 |  | PASS | step 1: test_data/TD-TC-000414.step1.auth-only.json; step 2: test_data/TD-TC-000414.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000415 |  | PASS | step 1: test_data/TD-TC-000415.step1.auth-only.json; step 2: test_data/TD-TC-000415.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000416 |  | PASS | test_data/TD-TC-000416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000638 |  | PASS | test_data/TD-TC-000638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000639 |  | PASS | step 1: test_data/TD-TC-000639.step1.auth-only.json; step 2: test_data/TD-TC-000639.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000640 |  | PASS | step 1: test_data/TD-TC-000640.step1.auth-only.json; step 2: test_data/TD-TC-000640.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000641 |  | PASS | step 1: test_data/TD-TC-000641.step1.auth-only.json; step 2: test_data/TD-TC-000641.step2.completion.json; step 3: test_data/TD-TC-000641.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000642 |  | PASS | step 1: test_data/TD-TC-000642.step1.auth-only.json; step 2: test_data/TD-TC-000642.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000643 |  | PASS | step 1: test_data/TD-TC-000643.step1.auth-only.json; step 2: test_data/TD-TC-000643.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000644 |  | PASS | step 1: test_data/TD-TC-000644.step1.auth-only.json; step 2: test_data/TD-TC-000644.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000645 |  | PASS | step 1: test_data/TD-TC-000645.step1.auth-only.json; step 2: test_data/TD-TC-000645.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000646 |  | PASS | step 1: test_data/TD-TC-000646.step1.auth-only.json; step 2: test_data/TD-TC-000646.step2.cancellation.json; step 3: test_data/TD-TC-000646.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000465 |  | PASS | test_data/TD-TC-000465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000466 |  | PASS | test_data/TD-TC-000466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000467 |  | PASS | step 1: test_data/TD-TC-000467.step1.auth-only.json; step 2: test_data/TD-TC-000467.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000468 |  | PASS | step 1: test_data/TD-TC-000468.step1.auth-only.json; step 2: test_data/TD-TC-000468.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000469 |  | PASS | step 1: test_data/TD-TC-000469.step1.auth-only.json; step 2: test_data/TD-TC-000469.step2.completion.json; step 3: test_data/TD-TC-000469.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000470 |  | PASS | step 1: test_data/TD-TC-000470.step1.auth-only.json; step 2: test_data/TD-TC-000470.step2.completion.json; step 3: test_data/TD-TC-000470.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000471 |  | PASS | step 1: test_data/TD-TC-000471.step1.auth-only.json; step 2: test_data/TD-TC-000471.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000472 |  | PASS | step 1: test_data/TD-TC-000472.step1.auth-only.json; step 2: test_data/TD-TC-000472.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000473 |  | PASS | step 1: test_data/TD-TC-000473.step1.auth-only.json; step 2: test_data/TD-TC-000473.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000474 |  | PASS | step 1: test_data/TD-TC-000474.step1.auth-only.json; step 2: test_data/TD-TC-000474.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000475 |  | PASS | step 1: test_data/TD-TC-000475.step1.auth-only.json; step 2: test_data/TD-TC-000475.step2.cancellation.json; step 3: test_data/TD-TC-000475.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000476 |  | PASS | step 1: test_data/TD-TC-000476.step1.auth-only.json; step 2: test_data/TD-TC-000476.step2.cancellation.json; step 3: test_data/TD-TC-000476.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000477 |  | PASS | step 1: test_data/TD-TC-000477.step1.auth-only.json; step 2: test_data/TD-TC-000477.step2.completion.json; step 3: test_data/TD-TC-000477.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000478 |  | PASS | step 1: test_data/TD-TC-000478.step1.auth-only.json; step 2: test_data/TD-TC-000478.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000479 |  | PASS | step 1: test_data/TD-TC-000479.step1.auth-only.json; step 2: test_data/TD-TC-000479.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-000480 |  | PASS | test_data/TD-TC-000480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000647 |  | PASS | test_data/TD-TC-000647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000648 |  | PASS | step 1: test_data/TD-TC-000648.step1.auth-only.json; step 2: test_data/TD-TC-000648.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000649 |  | PASS | step 1: test_data/TD-TC-000649.step1.auth-only.json; step 2: test_data/TD-TC-000649.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000650 |  | PASS | step 1: test_data/TD-TC-000650.step1.auth-only.json; step 2: test_data/TD-TC-000650.step2.completion.json; step 3: test_data/TD-TC-000650.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000651 |  | PASS | step 1: test_data/TD-TC-000651.step1.auth-only.json; step 2: test_data/TD-TC-000651.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000652 |  | PASS | step 1: test_data/TD-TC-000652.step1.auth-only.json; step 2: test_data/TD-TC-000652.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000653 |  | PASS | step 1: test_data/TD-TC-000653.step1.auth-only.json; step 2: test_data/TD-TC-000653.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000654 |  | PASS | step 1: test_data/TD-TC-000654.step1.auth-only.json; step 2: test_data/TD-TC-000654.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000655 |  | PASS | step 1: test_data/TD-TC-000655.step1.auth-only.json; step 2: test_data/TD-TC-000655.step2.cancellation.json; step 3: test_data/TD-TC-000655.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000449 |  | PASS | test_data/TD-TC-000449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000450 |  | PASS | test_data/TD-TC-000450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000451 |  | PASS | step 1: test_data/TD-TC-000451.step1.auth-only.json; step 2: test_data/TD-TC-000451.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000452 |  | PASS | step 1: test_data/TD-TC-000452.step1.auth-only.json; step 2: test_data/TD-TC-000452.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000453 |  | PASS | step 1: test_data/TD-TC-000453.step1.auth-only.json; step 2: test_data/TD-TC-000453.step2.completion.json; step 3: test_data/TD-TC-000453.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000454 |  | PASS | step 1: test_data/TD-TC-000454.step1.auth-only.json; step 2: test_data/TD-TC-000454.step2.completion.json; step 3: test_data/TD-TC-000454.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000455 |  | PASS | step 1: test_data/TD-TC-000455.step1.auth-only.json; step 2: test_data/TD-TC-000455.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000456 |  | PASS | step 1: test_data/TD-TC-000456.step1.auth-only.json; step 2: test_data/TD-TC-000456.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000457 |  | PASS | step 1: test_data/TD-TC-000457.step1.auth-only.json; step 2: test_data/TD-TC-000457.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000458 |  | PASS | step 1: test_data/TD-TC-000458.step1.auth-only.json; step 2: test_data/TD-TC-000458.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000459 |  | PASS | step 1: test_data/TD-TC-000459.step1.auth-only.json; step 2: test_data/TD-TC-000459.step2.cancellation.json; step 3: test_data/TD-TC-000459.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000460 |  | PASS | step 1: test_data/TD-TC-000460.step1.auth-only.json; step 2: test_data/TD-TC-000460.step2.cancellation.json; step 3: test_data/TD-TC-000460.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000461 |  | PASS | step 1: test_data/TD-TC-000461.step1.auth-only.json; step 2: test_data/TD-TC-000461.step2.completion.json; step 3: test_data/TD-TC-000461.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000462 |  | PASS | step 1: test_data/TD-TC-000462.step1.auth-only.json; step 2: test_data/TD-TC-000462.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000463 |  | PASS | step 1: test_data/TD-TC-000463.step1.auth-only.json; step 2: test_data/TD-TC-000463.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000464 |  | PASS | test_data/TD-TC-000464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000347 |  | PASS | test_data/TD-TC-000347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000348 |  | PASS | test_data/TD-TC-000348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000349 |  | PASS | step 1: test_data/TD-TC-000349.step1.auth-only.json; step 2: test_data/TD-TC-000349.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000350 |  | PASS | step 1: test_data/TD-TC-000350.step1.auth-only.json; step 2: test_data/TD-TC-000350.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000351 |  | PASS | step 1: test_data/TD-TC-000351.step1.auth-only.json; step 2: test_data/TD-TC-000351.step2.completion.json; step 3: test_data/TD-TC-000351.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000352 |  | PASS | step 1: test_data/TD-TC-000352.step1.auth-only.json; step 2: test_data/TD-TC-000352.step2.completion.json; step 3: test_data/TD-TC-000352.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000353 |  | PASS | step 1: test_data/TD-TC-000353.step1.auth-only.json; step 2: test_data/TD-TC-000353.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000354 |  | PASS | step 1: test_data/TD-TC-000354.step1.auth-only.json; step 2: test_data/TD-TC-000354.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000355 |  | PASS | step 1: test_data/TD-TC-000355.step1.auth-only.json; step 2: test_data/TD-TC-000355.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000356 |  | PASS | step 1: test_data/TD-TC-000356.step1.auth-only.json; step 2: test_data/TD-TC-000356.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000357 |  | PASS | step 1: test_data/TD-TC-000357.step1.auth-only.json; step 2: test_data/TD-TC-000357.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000358 |  | PASS | step 1: test_data/TD-TC-000358.step1.auth-only.json; step 2: test_data/TD-TC-000358.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000359 |  | PASS | step 1: test_data/TD-TC-000359.step1.auth-only.json; step 2: test_data/TD-TC-000359.step2.cancellation.json; step 3: test_data/TD-TC-000359.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000360 |  | PASS | step 1: test_data/TD-TC-000360.step1.auth-only.json; step 2: test_data/TD-TC-000360.step2.cancellation.json; step 3: test_data/TD-TC-000360.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000361 |  | PASS | step 1: test_data/TD-TC-000361.step1.auth-only.json; step 2: test_data/TD-TC-000361.step2.completion.json; step 3: test_data/TD-TC-000361.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000362 |  | PASS | step 1: test_data/TD-TC-000362.step1.auth-only.json; step 2: test_data/TD-TC-000362.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000363 |  | PASS | test_data/TD-TC-000363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000364 |  | PASS | step 1: test_data/TD-TC-000364.step1.auth-only.json; step 2: test_data/TD-TC-000364.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-000365 |  | PASS | test_data/TD-TC-000365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000607 |  | PASS | test_data/TD-TC-000607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000608 |  | PASS | step 1: test_data/TD-TC-000608.step1.auth-only.json; step 2: test_data/TD-TC-000608.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000609 |  | PASS | step 1: test_data/TD-TC-000609.step1.auth-only.json; step 2: test_data/TD-TC-000609.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000610 |  | PASS | step 1: test_data/TD-TC-000610.step1.auth-only.json; step 2: test_data/TD-TC-000610.step2.completion.json; step 3: test_data/TD-TC-000610.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000611 |  | PASS | step 1: test_data/TD-TC-000611.step1.auth-only.json; step 2: test_data/TD-TC-000611.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000612 |  | PASS | step 1: test_data/TD-TC-000612.step1.auth-only.json; step 2: test_data/TD-TC-000612.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000613 |  | PASS | step 1: test_data/TD-TC-000613.step1.auth-only.json; step 2: test_data/TD-TC-000613.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000614 |  | PASS | step 1: test_data/TD-TC-000614.step1.auth-only.json; step 2: test_data/TD-TC-000614.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000615 |  | PASS | step 1: test_data/TD-TC-000615.step1.auth-only.json; step 2: test_data/TD-TC-000615.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000616 |  | PASS | step 1: test_data/TD-TC-000616.step1.auth-only.json; step 2: test_data/TD-TC-000616.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000617 |  | PASS | step 1: test_data/TD-TC-000617.step1.auth-only.json; step 2: test_data/TD-TC-000617.step2.cancellation.json; step 3: test_data/TD-TC-000617.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000366 |  | PASS | test_data/TD-TC-000366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000367 |  | PASS | test_data/TD-TC-000367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000368 |  | PASS | step 1: test_data/TD-TC-000368.step1.auth-only.json; step 2: test_data/TD-TC-000368.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000369 |  | PASS | step 1: test_data/TD-TC-000369.step1.auth-only.json; step 2: test_data/TD-TC-000369.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000370 |  | PASS | step 1: test_data/TD-TC-000370.step1.auth-only.json; step 2: test_data/TD-TC-000370.step2.completion.json; step 3: test_data/TD-TC-000370.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000371 |  | PASS | step 1: test_data/TD-TC-000371.step1.auth-only.json; step 2: test_data/TD-TC-000371.step2.completion.json; step 3: test_data/TD-TC-000371.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000372 |  | PASS | step 1: test_data/TD-TC-000372.step1.auth-only.json; step 2: test_data/TD-TC-000372.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000373 |  | PASS | step 1: test_data/TD-TC-000373.step1.auth-only.json; step 2: test_data/TD-TC-000373.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000374 |  | PASS | step 1: test_data/TD-TC-000374.step1.auth-only.json; step 2: test_data/TD-TC-000374.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000375 |  | PASS | step 1: test_data/TD-TC-000375.step1.auth-only.json; step 2: test_data/TD-TC-000375.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000376 |  | PASS | step 1: test_data/TD-TC-000376.step1.auth-only.json; step 2: test_data/TD-TC-000376.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000377 |  | PASS | step 1: test_data/TD-TC-000377.step1.auth-only.json; step 2: test_data/TD-TC-000377.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000378 |  | PASS | step 1: test_data/TD-TC-000378.step1.auth-only.json; step 2: test_data/TD-TC-000378.step2.cancellation.json; step 3: test_data/TD-TC-000378.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000379 |  | PASS | step 1: test_data/TD-TC-000379.step1.auth-only.json; step 2: test_data/TD-TC-000379.step2.cancellation.json; step 3: test_data/TD-TC-000379.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000380 |  | PASS | step 1: test_data/TD-TC-000380.step1.auth-only.json; step 2: test_data/TD-TC-000380.step2.completion.json; step 3: test_data/TD-TC-000380.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000381 |  | PASS | step 1: test_data/TD-TC-000381.step1.auth-only.json; step 2: test_data/TD-TC-000381.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000382 |  | PASS | test_data/TD-TC-000382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000383 |  | PASS | step 1: test_data/TD-TC-000383.step1.auth-only.json; step 2: test_data/TD-TC-000383.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000384 |  | PASS | test_data/TD-TC-000384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000658 |  | PASS | test_data/TD-TC-000658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-000664 |  | PASS | test_data/TD-TC-000664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000618 |  | PASS | test_data/TD-TC-000618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000619 |  | PASS | step 1: test_data/TD-TC-000619.step1.auth-only.json; step 2: test_data/TD-TC-000619.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000620 |  | PASS | step 1: test_data/TD-TC-000620.step1.auth-only.json; step 2: test_data/TD-TC-000620.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000621 |  | PASS | step 1: test_data/TD-TC-000621.step1.auth-only.json; step 2: test_data/TD-TC-000621.step2.completion.json; step 3: test_data/TD-TC-000621.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000622 |  | PASS | step 1: test_data/TD-TC-000622.step1.auth-only.json; step 2: test_data/TD-TC-000622.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000623 |  | PASS | step 1: test_data/TD-TC-000623.step1.auth-only.json; step 2: test_data/TD-TC-000623.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000624 |  | PASS | step 1: test_data/TD-TC-000624.step1.auth-only.json; step 2: test_data/TD-TC-000624.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000625 |  | PASS | step 1: test_data/TD-TC-000625.step1.auth-only.json; step 2: test_data/TD-TC-000625.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000626 |  | PASS | step 1: test_data/TD-TC-000626.step1.auth-only.json; step 2: test_data/TD-TC-000626.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000627 |  | PASS | step 1: test_data/TD-TC-000627.step1.auth-only.json; step 2: test_data/TD-TC-000627.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000628 |  | PASS | step 1: test_data/TD-TC-000628.step1.auth-only.json; step 2: test_data/TD-TC-000628.step2.cancellation.json; step 3: test_data/TD-TC-000628.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000433 |  | PASS | test_data/TD-TC-000433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000434 |  | PASS | test_data/TD-TC-000434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000435 |  | PASS | step 1: test_data/TD-TC-000435.step1.auth-only.json; step 2: test_data/TD-TC-000435.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000436 |  | PASS | step 1: test_data/TD-TC-000436.step1.auth-only.json; step 2: test_data/TD-TC-000436.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000437 |  | PASS | step 1: test_data/TD-TC-000437.step1.auth-only.json; step 2: test_data/TD-TC-000437.step2.completion.json; step 3: test_data/TD-TC-000437.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000438 |  | PASS | step 1: test_data/TD-TC-000438.step1.auth-only.json; step 2: test_data/TD-TC-000438.step2.completion.json; step 3: test_data/TD-TC-000438.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000439 |  | PASS | step 1: test_data/TD-TC-000439.step1.auth-only.json; step 2: test_data/TD-TC-000439.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000440 |  | PASS | step 1: test_data/TD-TC-000440.step1.auth-only.json; step 2: test_data/TD-TC-000440.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000441 |  | PASS | step 1: test_data/TD-TC-000441.step1.auth-only.json; step 2: test_data/TD-TC-000441.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000442 |  | PASS | step 1: test_data/TD-TC-000442.step1.auth-only.json; step 2: test_data/TD-TC-000442.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000443 |  | PASS | step 1: test_data/TD-TC-000443.step1.auth-only.json; step 2: test_data/TD-TC-000443.step2.cancellation.json; step 3: test_data/TD-TC-000443.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000444 |  | PASS | step 1: test_data/TD-TC-000444.step1.auth-only.json; step 2: test_data/TD-TC-000444.step2.cancellation.json; step 3: test_data/TD-TC-000444.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000445 |  | PASS | step 1: test_data/TD-TC-000445.step1.auth-only.json; step 2: test_data/TD-TC-000445.step2.completion.json; step 3: test_data/TD-TC-000445.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000446 |  | PASS | step 1: test_data/TD-TC-000446.step1.auth-only.json; step 2: test_data/TD-TC-000446.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000447 |  | PASS | step 1: test_data/TD-TC-000447.step1.auth-only.json; step 2: test_data/TD-TC-000447.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-000448 |  | PASS | test_data/TD-TC-000448.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000385 |  | PASS | test_data/TD-TC-000385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000386 |  | PASS | test_data/TD-TC-000386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000387 |  | PASS | step 1: test_data/TD-TC-000387.step1.auth-only.json; step 2: test_data/TD-TC-000387.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000388 |  | PASS | step 1: test_data/TD-TC-000388.step1.auth-only.json; step 2: test_data/TD-TC-000388.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000389 |  | PASS | step 1: test_data/TD-TC-000389.step1.auth-only.json; step 2: test_data/TD-TC-000389.step2.completion.json; step 3: test_data/TD-TC-000389.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000390 |  | PASS | step 1: test_data/TD-TC-000390.step1.auth-only.json; step 2: test_data/TD-TC-000390.step2.completion.json; step 3: test_data/TD-TC-000390.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000391 |  | PASS | step 1: test_data/TD-TC-000391.step1.auth-only.json; step 2: test_data/TD-TC-000391.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000392 |  | PASS | step 1: test_data/TD-TC-000392.step1.auth-only.json; step 2: test_data/TD-TC-000392.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000393 |  | PASS | step 1: test_data/TD-TC-000393.step1.auth-only.json; step 2: test_data/TD-TC-000393.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000394 |  | PASS | step 1: test_data/TD-TC-000394.step1.auth-only.json; step 2: test_data/TD-TC-000394.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000395 |  | PASS | step 1: test_data/TD-TC-000395.step1.auth-only.json; step 2: test_data/TD-TC-000395.step2.cancellation.json; step 3: test_data/TD-TC-000395.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000396 |  | PASS | step 1: test_data/TD-TC-000396.step1.auth-only.json; step 2: test_data/TD-TC-000396.step2.cancellation.json; step 3: test_data/TD-TC-000396.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000397 |  | PASS | step 1: test_data/TD-TC-000397.step1.auth-only.json; step 2: test_data/TD-TC-000397.step2.completion.json; step 3: test_data/TD-TC-000397.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000398 |  | PASS | step 1: test_data/TD-TC-000398.step1.auth-only.json; step 2: test_data/TD-TC-000398.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000399 |  | PASS | step 1: test_data/TD-TC-000399.step1.auth-only.json; step 2: test_data/TD-TC-000399.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-000400 |  | PASS | test_data/TD-TC-000400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000629 |  | PASS | test_data/TD-TC-000629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000630 |  | PASS | step 1: test_data/TD-TC-000630.step1.auth-only.json; step 2: test_data/TD-TC-000630.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000631 |  | PASS | step 1: test_data/TD-TC-000631.step1.auth-only.json; step 2: test_data/TD-TC-000631.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000632 |  | PASS | step 1: test_data/TD-TC-000632.step1.auth-only.json; step 2: test_data/TD-TC-000632.step2.completion.json; step 3: test_data/TD-TC-000632.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000633 |  | PASS | step 1: test_data/TD-TC-000633.step1.auth-only.json; step 2: test_data/TD-TC-000633.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000634 |  | PASS | step 1: test_data/TD-TC-000634.step1.auth-only.json; step 2: test_data/TD-TC-000634.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000635 |  | PASS | step 1: test_data/TD-TC-000635.step1.auth-only.json; step 2: test_data/TD-TC-000635.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000636 |  | PASS | step 1: test_data/TD-TC-000636.step1.auth-only.json; step 2: test_data/TD-TC-000636.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000637 |  | PASS | step 1: test_data/TD-TC-000637.step1.auth-only.json; step 2: test_data/TD-TC-000637.step2.cancellation.json; step 3: test_data/TD-TC-000637.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000417 |  | PASS | test_data/TD-TC-000417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000418 |  | PASS | test_data/TD-TC-000418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000419 |  | PASS | step 1: test_data/TD-TC-000419.step1.auth-only.json; step 2: test_data/TD-TC-000419.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000420 |  | PASS | step 1: test_data/TD-TC-000420.step1.auth-only.json; step 2: test_data/TD-TC-000420.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000421 |  | PASS | step 1: test_data/TD-TC-000421.step1.auth-only.json; step 2: test_data/TD-TC-000421.step2.completion.json; step 3: test_data/TD-TC-000421.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000422 |  | PASS | step 1: test_data/TD-TC-000422.step1.auth-only.json; step 2: test_data/TD-TC-000422.step2.completion.json; step 3: test_data/TD-TC-000422.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000423 |  | PASS | step 1: test_data/TD-TC-000423.step1.auth-only.json; step 2: test_data/TD-TC-000423.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000424 |  | PASS | step 1: test_data/TD-TC-000424.step1.auth-only.json; step 2: test_data/TD-TC-000424.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000425 |  | PASS | step 1: test_data/TD-TC-000425.step1.auth-only.json; step 2: test_data/TD-TC-000425.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000426 |  | PASS | step 1: test_data/TD-TC-000426.step1.auth-only.json; step 2: test_data/TD-TC-000426.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000427 |  | PASS | step 1: test_data/TD-TC-000427.step1.auth-only.json; step 2: test_data/TD-TC-000427.step2.cancellation.json; step 3: test_data/TD-TC-000427.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000428 |  | PASS | step 1: test_data/TD-TC-000428.step1.auth-only.json; step 2: test_data/TD-TC-000428.step2.cancellation.json; step 3: test_data/TD-TC-000428.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000429 |  | PASS | step 1: test_data/TD-TC-000429.step1.auth-only.json; step 2: test_data/TD-TC-000429.step2.completion.json; step 3: test_data/TD-TC-000429.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000430 |  | PASS | step 1: test_data/TD-TC-000430.step1.auth-only.json; step 2: test_data/TD-TC-000430.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000431 |  | PASS | step 1: test_data/TD-TC-000431.step1.auth-only.json; step 2: test_data/TD-TC-000431.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-000432 |  | PASS | test_data/TD-TC-000432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000562 |  | PASS | test_data/TD-TC-000562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000563 |  | PASS | step 1: test_data/TD-TC-000563.step1.balance-inquiry.json; step 2: test_data/TD-TC-000563.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000564 |  | PASS | test_data/TD-TC-000564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-000574 |  | PASS | test_data/TD-TC-000574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-000575 |  | PASS | step 1: test_data/TD-TC-000575.step1.balance-inquiry.json; step 2: test_data/TD-TC-000575.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-000576 |  | PASS | test_data/TD-TC-000576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000571 |  | PASS | test_data/TD-TC-000571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000572 |  | PASS | step 1: test_data/TD-TC-000572.step1.balance-inquiry.json; step 2: test_data/TD-TC-000572.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000573 |  | PASS | test_data/TD-TC-000573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-000551 |  | PASS | test_data/TD-TC-000551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-000552 |  | PASS | step 1: test_data/TD-TC-000552.step1.balance-inquiry.json; step 2: test_data/TD-TC-000552.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-000553 |  | PASS | test_data/TD-TC-000553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-000554 |  | PASS | test_data/TD-TC-000554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-000555 |  | PASS | test_data/TD-TC-000555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-000556 |  | PASS | step 1: test_data/TD-TC-000556.step1.balance-inquiry.json; step 2: test_data/TD-TC-000556.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-000557 |  | PASS | test_data/TD-TC-000557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-000558 |  | PASS | test_data/TD-TC-000558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-000662 |  | PASS | test_data/TD-TC-000662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-000568 |  | PASS | test_data/TD-TC-000568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-000569 |  | PASS | step 1: test_data/TD-TC-000569.step1.balance-inquiry.json; step 2: test_data/TD-TC-000569.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-000570 |  | PASS | test_data/TD-TC-000570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-000559 |  | PASS | test_data/TD-TC-000559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-000560 |  | PASS | step 1: test_data/TD-TC-000560.step1.balance-inquiry.json; step 2: test_data/TD-TC-000560.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-000561 |  | PASS | test_data/TD-TC-000561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-000565 |  | PASS | test_data/TD-TC-000565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-000566 |  | PASS | step 1: test_data/TD-TC-000566.step1.balance-inquiry.json; step 2: test_data/TD-TC-000566.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-000567 |  | PASS | test_data/TD-TC-000567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000498 |  | PASS | test_data/TD-TC-000498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000499 |  | PASS | test_data/TD-TC-000499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000500 |  | PASS | step 1: test_data/TD-TC-000500.step1.moto-auth-only.json; step 2: test_data/TD-TC-000500.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000501 |  | PASS | step 1: test_data/TD-TC-000501.step1.moto-auth-only.json; step 2: test_data/TD-TC-000501.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000502 |  | PASS | step 1: test_data/TD-TC-000502.step1.moto-auth-only.json; step 2: test_data/TD-TC-000502.step2.cancellation.json; step 3: test_data/TD-TC-000502.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000503 |  | PASS | step 1: test_data/TD-TC-000503.step1.moto-auth-only.json; step 2: test_data/TD-TC-000503.step2.cancellation.json; step 3: test_data/TD-TC-000503.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000504 |  | PASS | step 1: test_data/TD-TC-000504.step1.moto-auth-only.json; step 2: test_data/TD-TC-000504.step2.completion.json; step 3: test_data/TD-TC-000504.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000505 |  | PASS | step 1: test_data/TD-TC-000505.step1.moto-auth-only.json; step 2: test_data/TD-TC-000505.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000506 |  | PASS | step 1: test_data/TD-TC-000506.step1.moto-auth-only.json; step 2: test_data/TD-TC-000506.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000507 |  | PASS | test_data/TD-TC-000507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-000508 |  | PASS | test_data/TD-TC-000508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000481 |  | PASS | test_data/TD-TC-000481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000482 |  | PASS | test_data/TD-TC-000482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000483 |  | PASS | step 1: test_data/TD-TC-000483.step1.moto-auth-only.json; step 2: test_data/TD-TC-000483.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000484 |  | PASS | step 1: test_data/TD-TC-000484.step1.moto-auth-only.json; step 2: test_data/TD-TC-000484.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000485 |  | PASS | step 1: test_data/TD-TC-000485.step1.moto-auth-only.json; step 2: test_data/TD-TC-000485.step2.cancellation.json; step 3: test_data/TD-TC-000485.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000486 |  | PASS | step 1: test_data/TD-TC-000486.step1.moto-auth-only.json; step 2: test_data/TD-TC-000486.step2.cancellation.json; step 3: test_data/TD-TC-000486.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000487 |  | PASS | step 1: test_data/TD-TC-000487.step1.moto-auth-only.json; step 2: test_data/TD-TC-000487.step2.completion.json; step 3: test_data/TD-TC-000487.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000488 |  | PASS | step 1: test_data/TD-TC-000488.step1.moto-auth-only.json; step 2: test_data/TD-TC-000488.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000489 |  | PASS | step 1: test_data/TD-TC-000489.step1.moto-auth-only.json; step 2: test_data/TD-TC-000489.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000490 |  | PASS | test_data/TD-TC-000490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000491 |  | PASS | test_data/TD-TC-000491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000492 |  | PASS | test_data/TD-TC-000492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000493 |  | PASS | test_data/TD-TC-000493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000494 |  | PASS | test_data/TD-TC-000494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000495 |  | PASS | test_data/TD-TC-000495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000496 |  | PASS | test_data/TD-TC-000496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-000497 |  | PASS | test_data/TD-TC-000497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000337 |  | PASS | test_data/TD-TC-000337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000338 |  | PASS | step 1: test_data/TD-TC-000338.step1.moto-purchase.json; step 2: test_data/TD-TC-000338.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000339 |  | PASS | step 1: test_data/TD-TC-000339.step1.moto-purchase.json; step 2: test_data/TD-TC-000339.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000340 |  | PASS | step 1: test_data/TD-TC-000340.step1.moto-purchase.json; step 2: test_data/TD-TC-000340.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000341 |  | PASS | step 1: test_data/TD-TC-000341.step1.moto-purchase.json; step 2: test_data/TD-TC-000341.step2.timeout-reversal.json; step 3: test_data/TD-TC-000341.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000342 |  | PASS | step 1: test_data/TD-TC-000342.step1.moto-purchase.json; step 2: test_data/TD-TC-000342.step2.moto-reversal.json; step 3: test_data/TD-TC-000342.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000343 |  | PASS | step 1: test_data/TD-TC-000343.step1.moto-purchase.json; step 2: test_data/TD-TC-000343.step2.timeout-reversal.json; step 3: test_data/TD-TC-000343.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000344 |  | PASS | step 1: test_data/TD-TC-000344.step1.moto-purchase.json; step 2: test_data/TD-TC-000344.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000345 |  | PASS | test_data/TD-TC-000345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000346 |  | PASS | test_data/TD-TC-000346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000327 |  | PASS | test_data/TD-TC-000327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000328 |  | PASS | step 1: test_data/TD-TC-000328.step1.moto-purchase.json; step 2: test_data/TD-TC-000328.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000329 |  | PASS | step 1: test_data/TD-TC-000329.step1.moto-purchase.json; step 2: test_data/TD-TC-000329.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000330 |  | PASS | step 1: test_data/TD-TC-000330.step1.moto-purchase.json; step 2: test_data/TD-TC-000330.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000331 |  | PASS | step 1: test_data/TD-TC-000331.step1.moto-purchase.json; step 2: test_data/TD-TC-000331.step2.timeout-reversal.json; step 3: test_data/TD-TC-000331.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000332 |  | PASS | step 1: test_data/TD-TC-000332.step1.moto-purchase.json; step 2: test_data/TD-TC-000332.step2.moto-reversal.json; step 3: test_data/TD-TC-000332.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000333 |  | PASS | step 1: test_data/TD-TC-000333.step1.moto-purchase.json; step 2: test_data/TD-TC-000333.step2.timeout-reversal.json; step 3: test_data/TD-TC-000333.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000334 |  | PASS | step 1: test_data/TD-TC-000334.step1.moto-purchase.json; step 2: test_data/TD-TC-000334.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000335 |  | PASS | test_data/TD-TC-000335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-000336 |  | PASS | test_data/TD-TC-000336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000132 |  | PASS | test_data/TD-TC-000132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000134 |  | PASS | test_data/TD-TC-000134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000135 |  | PASS | test_data/TD-TC-000135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000136 |  | PASS | test_data/TD-TC-000136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000137 |  | PASS | test_data/TD-TC-000137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000139 |  | PASS | test_data/TD-TC-000139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000140 |  | PASS | test_data/TD-TC-000140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000146 |  | PASS | test_data/TD-TC-000146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000147 |  | PASS | test_data/TD-TC-000147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000148 |  | PASS | test_data/TD-TC-000148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000149 |  | PASS | test_data/TD-TC-000149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000150 |  | PASS | test_data/TD-TC-000150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000151 |  | PASS | test_data/TD-TC-000151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000152 |  | PASS | test_data/TD-TC-000152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000153 |  | PASS | test_data/TD-TC-000153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000154 |  | PASS | test_data/TD-TC-000154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000155 |  | PASS | step 1: test_data/TD-TC-000155.step1.purchase.json; step 2: test_data/TD-TC-000155.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000156 |  | PASS | step 1: test_data/TD-TC-000156.step1.purchase.json; step 2: test_data/TD-TC-000156.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000157 |  | PASS | step 1: test_data/TD-TC-000157.step1.purchase.json; step 2: test_data/TD-TC-000157.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000158 |  | PASS | step 1: test_data/TD-TC-000158.step1.purchase.json; step 2: test_data/TD-TC-000158.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000159 |  | PASS | step 1: test_data/TD-TC-000159.step1.purchase.json; step 2: test_data/TD-TC-000159.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000160 |  | PASS | step 1: test_data/TD-TC-000160.step1.purchase.json; step 2: test_data/TD-TC-000160.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000161 |  | PASS | step 1: test_data/TD-TC-000161.step1.purchase.json; step 2: test_data/TD-TC-000161.step2.timeout-reversal.json; step 3: test_data/TD-TC-000161.step3.timeout-reversal.json; step 4: test_data/TD-TC-000161.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000162 |  | PASS | step 1: test_data/TD-TC-000162.step1.purchase.json; step 2: test_data/TD-TC-000162.step2.reversal.json; step 3: test_data/TD-TC-000162.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000163 |  | PASS | step 1: test_data/TD-TC-000163.step1.purchase.json; step 2: test_data/TD-TC-000163.step2.timeout-reversal.json; step 3: test_data/TD-TC-000163.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000164 |  | PASS | step 1: test_data/TD-TC-000164.step1.purchase.json; step 2: test_data/TD-TC-000164.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000166 |  | PASS | test_data/TD-TC-000166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000167 |  | PASS | test_data/TD-TC-000167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000595 |  | PASS | test_data/TD-TC-000595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000597 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000598 |  | PASS | step 1: test_data/TD-TC-000598.step1.purchase.json; step 2: test_data/TD-TC-000598.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000600 |  | PASS | test_data/TD-TC-000600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000287 |  | PASS | test_data/TD-TC-000287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000289 |  | PASS | test_data/TD-TC-000289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000290 |  | PASS | test_data/TD-TC-000290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000291 |  | PASS | test_data/TD-TC-000291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000292 |  | PASS | test_data/TD-TC-000292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000294 |  | PASS | test_data/TD-TC-000294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000295 |  | PASS | test_data/TD-TC-000295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000301 |  | PASS | test_data/TD-TC-000301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000302 |  | PASS | test_data/TD-TC-000302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000303 |  | PASS | test_data/TD-TC-000303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000304 |  | PASS | test_data/TD-TC-000304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000305 |  | PASS | test_data/TD-TC-000305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000306 |  | PASS | test_data/TD-TC-000306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000307 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000308 |  | PASS | test_data/TD-TC-000308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000309 |  | PASS | test_data/TD-TC-000309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000310 |  | PASS | test_data/TD-TC-000310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000311 |  | PASS | step 1: test_data/TD-TC-000311.step1.purchase.json; step 2: test_data/TD-TC-000311.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000312 |  | PASS | step 1: test_data/TD-TC-000312.step1.purchase.json; step 2: test_data/TD-TC-000312.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000313 |  | PASS | step 1: test_data/TD-TC-000313.step1.purchase.json; step 2: test_data/TD-TC-000313.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000314 |  | PASS | step 1: test_data/TD-TC-000314.step1.purchase.json; step 2: test_data/TD-TC-000314.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000315 |  | PASS | step 1: test_data/TD-TC-000315.step1.purchase.json; step 2: test_data/TD-TC-000315.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000316 |  | PASS | step 1: test_data/TD-TC-000316.step1.purchase.json; step 2: test_data/TD-TC-000316.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000317 |  | PASS | step 1: test_data/TD-TC-000317.step1.purchase.json; step 2: test_data/TD-TC-000317.step2.timeout-reversal.json; step 3: test_data/TD-TC-000317.step3.timeout-reversal.json; step 4: test_data/TD-TC-000317.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000318 |  | PASS | step 1: test_data/TD-TC-000318.step1.purchase.json; step 2: test_data/TD-TC-000318.step2.reversal.json; step 3: test_data/TD-TC-000318.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000319 |  | PASS | step 1: test_data/TD-TC-000319.step1.purchase.json; step 2: test_data/TD-TC-000319.step2.timeout-reversal.json; step 3: test_data/TD-TC-000319.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000320 |  | PASS | step 1: test_data/TD-TC-000320.step1.purchase.json; step 2: test_data/TD-TC-000320.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000322 |  | PASS | test_data/TD-TC-000322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-000323 |  | PASS | test_data/TD-TC-000323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000601 |  | PASS | test_data/TD-TC-000601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000603 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000604 |  | PASS | step 1: test_data/TD-TC-000604.step1.purchase.json; step 2: test_data/TD-TC-000604.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000606 |  | PASS | test_data/TD-TC-000606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000249 |  | PASS | test_data/TD-TC-000249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000251 |  | PASS | test_data/TD-TC-000251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000252 |  | PASS | test_data/TD-TC-000252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000253 |  | PASS | test_data/TD-TC-000253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000254 |  | PASS | test_data/TD-TC-000254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000256 |  | PASS | test_data/TD-TC-000256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000257 |  | PASS | test_data/TD-TC-000257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000263 |  | PASS | test_data/TD-TC-000263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000264 |  | PASS | test_data/TD-TC-000264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000265 |  | PASS | test_data/TD-TC-000265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000266 |  | PASS | test_data/TD-TC-000266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000267 |  | PASS | test_data/TD-TC-000267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000268 |  | PASS | test_data/TD-TC-000268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000269 |  | PASS | test_data/TD-TC-000269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000270 |  | PASS | test_data/TD-TC-000270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000271 |  | PASS | step 1: test_data/TD-TC-000271.step1.purchase.json; step 2: test_data/TD-TC-000271.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000272 |  | PASS | step 1: test_data/TD-TC-000272.step1.purchase.json; step 2: test_data/TD-TC-000272.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000273 |  | PASS | step 1: test_data/TD-TC-000273.step1.purchase.json; step 2: test_data/TD-TC-000273.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000274 |  | PASS | step 1: test_data/TD-TC-000274.step1.purchase.json; step 2: test_data/TD-TC-000274.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000275 |  | PASS | step 1: test_data/TD-TC-000275.step1.purchase.json; step 2: test_data/TD-TC-000275.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000276 |  | PASS | step 1: test_data/TD-TC-000276.step1.purchase.json; step 2: test_data/TD-TC-000276.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000277 |  | PASS | step 1: test_data/TD-TC-000277.step1.purchase.json; step 2: test_data/TD-TC-000277.step2.timeout-reversal.json; step 3: test_data/TD-TC-000277.step3.timeout-reversal.json; step 4: test_data/TD-TC-000277.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000278 |  | PASS | step 1: test_data/TD-TC-000278.step1.purchase.json; step 2: test_data/TD-TC-000278.step2.reversal.json; step 3: test_data/TD-TC-000278.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000279 |  | PASS | step 1: test_data/TD-TC-000279.step1.purchase.json; step 2: test_data/TD-TC-000279.step2.timeout-reversal.json; step 3: test_data/TD-TC-000279.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000280 |  | PASS | step 1: test_data/TD-TC-000280.step1.purchase.json; step 2: test_data/TD-TC-000280.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000282 |  | PASS | test_data/TD-TC-000282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000283 |  | PASS | test_data/TD-TC-000283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000001 |  | PASS | test_data/TD-TC-000001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000002 |  | PASS | test_data/TD-TC-000002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000003 |  | PASS | test_data/TD-TC-000003.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000004 |  | PASS | test_data/TD-TC-000004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000005 |  | PASS | test_data/TD-TC-000005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000006 |  | PASS | test_data/TD-TC-000006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000007 |  | PASS | test_data/TD-TC-000007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000008 |  | PASS | test_data/TD-TC-000008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000009 |  | PASS | test_data/TD-TC-000009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000010 |  | PASS | test_data/TD-TC-000010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000011 |  | PASS | test_data/TD-TC-000011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000012 |  | PASS | test_data/TD-TC-000012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000013 |  | PASS | test_data/TD-TC-000013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000014 |  | PASS | test_data/TD-TC-000014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000015 |  | PASS | test_data/TD-TC-000015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000016 |  | PASS | test_data/TD-TC-000016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000017 |  | PASS | test_data/TD-TC-000017.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000018 |  | PASS | test_data/TD-TC-000018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000019 |  | PASS | test_data/TD-TC-000019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000020 |  | PASS | test_data/TD-TC-000020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000021 |  | PASS | test_data/TD-TC-000021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000022 |  | PASS | test_data/TD-TC-000022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000023 |  | PASS | test_data/TD-TC-000023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000024 |  | PASS | test_data/TD-TC-000024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000025 |  | PASS | test_data/TD-TC-000025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000026 |  | PASS | step 1: test_data/TD-TC-000026.step1.purchase.json; step 2: test_data/TD-TC-000026.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000027 |  | PASS | step 1: test_data/TD-TC-000027.step1.purchase.json; step 2: test_data/TD-TC-000027.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000028 |  | PASS | step 1: test_data/TD-TC-000028.step1.purchase.json; step 2: test_data/TD-TC-000028.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000029 |  | PASS | step 1: test_data/TD-TC-000029.step1.purchase.json; step 2: test_data/TD-TC-000029.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000030 |  | PASS | step 1: test_data/TD-TC-000030.step1.purchase.json; step 2: test_data/TD-TC-000030.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000031 |  | PASS | step 1: test_data/TD-TC-000031.step1.purchase.json; step 2: test_data/TD-TC-000031.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000032 |  | PASS | step 1: test_data/TD-TC-000032.step1.purchase.json; step 2: test_data/TD-TC-000032.step2.timeout-reversal.json; step 3: test_data/TD-TC-000032.step3.timeout-reversal.json; step 4: test_data/TD-TC-000032.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000033 |  | PASS | step 1: test_data/TD-TC-000033.step1.purchase.json; step 2: test_data/TD-TC-000033.step2.reversal.json; step 3: test_data/TD-TC-000033.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000034 |  | PASS | step 1: test_data/TD-TC-000034.step1.purchase.json; step 2: test_data/TD-TC-000034.step2.timeout-reversal.json; step 3: test_data/TD-TC-000034.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000035 |  | PASS | step 1: test_data/TD-TC-000035.step1.purchase.json; step 2: test_data/TD-TC-000035.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000036 |  | PASS | test_data/TD-TC-000036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000037 |  | PASS | test_data/TD-TC-000037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000038 |  | PASS | test_data/TD-TC-000038.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000039 |  | PASS | test_data/TD-TC-000039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000040 |  | PASS | test_data/TD-TC-000040.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000041 |  | PASS | test_data/TD-TC-000041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000663 |  | PASS | test_data/TD-TC-000663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request | TC-000656 |  | PASS | test_data/TD-TC-000656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000577 |  | PASS | test_data/TD-TC-000577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000578 |  | PASS | test_data/TD-TC-000578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000579 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000580 |  | PASS | step 1: test_data/TD-TC-000580.step1.purchase.json; step 2: test_data/TD-TC-000580.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000581 |  | PASS | test_data/TD-TC-000581.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-000582 |  | PASS | test_data/TD-TC-000582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000042 |  | PASS | test_data/TD-TC-000042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000043 |  | PASS | test_data/TD-TC-000043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000044 |  | PASS | test_data/TD-TC-000044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000045 |  | PASS | test_data/TD-TC-000045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000046 |  | PASS | test_data/TD-TC-000046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000047 |  | PASS | test_data/TD-TC-000047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000048 |  | PASS | test_data/TD-TC-000048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000049 |  | PASS | test_data/TD-TC-000049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000050 |  | PASS | test_data/TD-TC-000050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000051 |  | PASS | test_data/TD-TC-000051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000052 |  | PASS | test_data/TD-TC-000052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000053 |  | PASS | test_data/TD-TC-000053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000054 |  | PASS | test_data/TD-TC-000054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000055 |  | PASS | test_data/TD-TC-000055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000056 |  | PASS | test_data/TD-TC-000056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000057 |  | PASS | test_data/TD-TC-000057.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000058 |  | PASS | test_data/TD-TC-000058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000059 |  | PASS | test_data/TD-TC-000059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000060 |  | PASS | test_data/TD-TC-000060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000061 |  | PASS | test_data/TD-TC-000061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000062 |  | PASS | test_data/TD-TC-000062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000063 |  | PASS | test_data/TD-TC-000063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000064 |  | PASS | test_data/TD-TC-000064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000065 |  | PASS | test_data/TD-TC-000065.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000066 |  | PASS | step 1: test_data/TD-TC-000066.step1.purchase.json; step 2: test_data/TD-TC-000066.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000067 |  | PASS | step 1: test_data/TD-TC-000067.step1.purchase.json; step 2: test_data/TD-TC-000067.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000068 |  | PASS | step 1: test_data/TD-TC-000068.step1.purchase.json; step 2: test_data/TD-TC-000068.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000069 |  | PASS | step 1: test_data/TD-TC-000069.step1.purchase.json; step 2: test_data/TD-TC-000069.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000070 |  | PASS | step 1: test_data/TD-TC-000070.step1.purchase.json; step 2: test_data/TD-TC-000070.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000071 |  | PASS | step 1: test_data/TD-TC-000071.step1.purchase.json; step 2: test_data/TD-TC-000071.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000072 |  | PASS | step 1: test_data/TD-TC-000072.step1.purchase.json; step 2: test_data/TD-TC-000072.step2.timeout-reversal.json; step 3: test_data/TD-TC-000072.step3.timeout-reversal.json; step 4: test_data/TD-TC-000072.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000073 |  | PASS | step 1: test_data/TD-TC-000073.step1.purchase.json; step 2: test_data/TD-TC-000073.step2.reversal.json; step 3: test_data/TD-TC-000073.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000074 |  | PASS | step 1: test_data/TD-TC-000074.step1.purchase.json; step 2: test_data/TD-TC-000074.step2.timeout-reversal.json; step 3: test_data/TD-TC-000074.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000075 |  | PASS | step 1: test_data/TD-TC-000075.step1.purchase.json; step 2: test_data/TD-TC-000075.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000076 |  | PASS | test_data/TD-TC-000076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000077 |  | PASS | test_data/TD-TC-000077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000078 |  | PASS | test_data/TD-TC-000078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000079 |  | PASS | test_data/TD-TC-000079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000080 |  | PASS | test_data/TD-TC-000080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000081 |  | PASS | test_data/TD-TC-000081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000661 |  | PASS | test_data/TD-TC-000661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request | TC-000657 |  | PASS | test_data/TD-TC-000657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000583 |  | PASS | test_data/TD-TC-000583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000584 |  | PASS | test_data/TD-TC-000584.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000585 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000586 |  | PASS | step 1: test_data/TD-TC-000586.step1.purchase.json; step 2: test_data/TD-TC-000586.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000587 |  | PASS | test_data/TD-TC-000587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-000588 |  | PASS | test_data/TD-TC-000588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000210 |  | PASS | test_data/TD-TC-000210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000212 |  | PASS | test_data/TD-TC-000212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000213 |  | PASS | test_data/TD-TC-000213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000214 |  | PASS | test_data/TD-TC-000214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000215 |  | PASS | test_data/TD-TC-000215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000217 |  | PASS | test_data/TD-TC-000217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000218 |  | PASS | test_data/TD-TC-000218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000224 |  | PASS | test_data/TD-TC-000224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000225 |  | PASS | test_data/TD-TC-000225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000226 |  | PASS | test_data/TD-TC-000226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000227 |  | PASS | test_data/TD-TC-000227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000228 |  | PASS | test_data/TD-TC-000228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000229 |  | PASS | test_data/TD-TC-000229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000230 |  | PASS | test_data/TD-TC-000230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000231 |  | PASS | test_data/TD-TC-000231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000232 |  | PASS | test_data/TD-TC-000232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000233 |  | PASS | step 1: test_data/TD-TC-000233.step1.purchase.json; step 2: test_data/TD-TC-000233.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000234 |  | PASS | step 1: test_data/TD-TC-000234.step1.purchase.json; step 2: test_data/TD-TC-000234.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000235 |  | PASS | step 1: test_data/TD-TC-000235.step1.purchase.json; step 2: test_data/TD-TC-000235.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000236 |  | PASS | step 1: test_data/TD-TC-000236.step1.purchase.json; step 2: test_data/TD-TC-000236.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000237 |  | PASS | step 1: test_data/TD-TC-000237.step1.purchase.json; step 2: test_data/TD-TC-000237.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000238 |  | PASS | step 1: test_data/TD-TC-000238.step1.purchase.json; step 2: test_data/TD-TC-000238.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000239 |  | PASS | step 1: test_data/TD-TC-000239.step1.purchase.json; step 2: test_data/TD-TC-000239.step2.timeout-reversal.json; step 3: test_data/TD-TC-000239.step3.timeout-reversal.json; step 4: test_data/TD-TC-000239.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000240 |  | PASS | step 1: test_data/TD-TC-000240.step1.purchase.json; step 2: test_data/TD-TC-000240.step2.reversal.json; step 3: test_data/TD-TC-000240.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000241 |  | PASS | step 1: test_data/TD-TC-000241.step1.purchase.json; step 2: test_data/TD-TC-000241.step2.timeout-reversal.json; step 3: test_data/TD-TC-000241.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000242 |  | PASS | step 1: test_data/TD-TC-000242.step1.purchase.json; step 2: test_data/TD-TC-000242.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000244 |  | PASS | test_data/TD-TC-000244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000245 |  | PASS | test_data/TD-TC-000245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000082 |  | PASS | test_data/TD-TC-000082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000084 |  | PASS | test_data/TD-TC-000084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000085 |  | PASS | test_data/TD-TC-000085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000086 |  | PASS | test_data/TD-TC-000086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000087 |  | PASS | test_data/TD-TC-000087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000089 |  | PASS | test_data/TD-TC-000089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000090 |  | PASS | test_data/TD-TC-000090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000096 |  | PASS | test_data/TD-TC-000096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000097 |  | PASS | test_data/TD-TC-000097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000098 |  | PASS | test_data/TD-TC-000098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000099 |  | PASS | test_data/TD-TC-000099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000100 |  | PASS | test_data/TD-TC-000100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000101 |  | PASS | test_data/TD-TC-000101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000102 |  | PASS | test_data/TD-TC-000102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000103 |  | PASS | test_data/TD-TC-000103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000104 |  | PASS | test_data/TD-TC-000104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000105 |  | PASS | test_data/TD-TC-000105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000106 |  | PASS | test_data/TD-TC-000106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000107 |  | PASS | test_data/TD-TC-000107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000108 |  | PASS | step 1: test_data/TD-TC-000108.step1.purchase.json; step 2: test_data/TD-TC-000108.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000109 |  | PASS | step 1: test_data/TD-TC-000109.step1.purchase.json; step 2: test_data/TD-TC-000109.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000110 |  | PASS | step 1: test_data/TD-TC-000110.step1.purchase.json; step 2: test_data/TD-TC-000110.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000111 |  | PASS | step 1: test_data/TD-TC-000111.step1.purchase.json; step 2: test_data/TD-TC-000111.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000112 |  | PASS | step 1: test_data/TD-TC-000112.step1.purchase.json; step 2: test_data/TD-TC-000112.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000113 |  | PASS | step 1: test_data/TD-TC-000113.step1.purchase.json; step 2: test_data/TD-TC-000113.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000114 |  | PASS | step 1: test_data/TD-TC-000114.step1.purchase.json; step 2: test_data/TD-TC-000114.step2.timeout-reversal.json; step 3: test_data/TD-TC-000114.step3.timeout-reversal.json; step 4: test_data/TD-TC-000114.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000115 |  | PASS | step 1: test_data/TD-TC-000115.step1.purchase.json; step 2: test_data/TD-TC-000115.step2.reversal.json; step 3: test_data/TD-TC-000115.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000116 |  | PASS | step 1: test_data/TD-TC-000116.step1.purchase.json; step 2: test_data/TD-TC-000116.step2.timeout-reversal.json; step 3: test_data/TD-TC-000116.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000117 |  | PASS | step 1: test_data/TD-TC-000117.step1.purchase.json; step 2: test_data/TD-TC-000117.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000119 |  | PASS | test_data/TD-TC-000119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000120 |  | PASS | test_data/TD-TC-000120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000124 |  | PASS | test_data/TD-TC-000124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000131 |  | PASS | test_data/TD-TC-000131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000589 |  | PASS | test_data/TD-TC-000589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000591 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000592 |  | PASS | step 1: test_data/TD-TC-000592.step1.purchase.json; step 2: test_data/TD-TC-000592.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-000594 |  | PASS | test_data/TD-TC-000594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000171 |  | PASS | test_data/TD-TC-000171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000173 |  | PASS | test_data/TD-TC-000173.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000174 |  | PASS | test_data/TD-TC-000174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000175 |  | PASS | test_data/TD-TC-000175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000176 |  | PASS | test_data/TD-TC-000176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000178 |  | PASS | test_data/TD-TC-000178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000179 |  | PASS | test_data/TD-TC-000179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000185 |  | PASS | test_data/TD-TC-000185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000186 |  | PASS | test_data/TD-TC-000186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000187 |  | PASS | test_data/TD-TC-000187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000188 |  | PASS | test_data/TD-TC-000188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000189 |  | PASS | test_data/TD-TC-000189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000190 |  | PASS | test_data/TD-TC-000190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000191 |  | PASS | test_data/TD-TC-000191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000192 |  | PASS | test_data/TD-TC-000192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000193 |  | PASS | test_data/TD-TC-000193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000194 |  | PASS | step 1: test_data/TD-TC-000194.step1.purchase.json; step 2: test_data/TD-TC-000194.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000195 |  | PASS | step 1: test_data/TD-TC-000195.step1.purchase.json; step 2: test_data/TD-TC-000195.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000196 |  | PASS | step 1: test_data/TD-TC-000196.step1.purchase.json; step 2: test_data/TD-TC-000196.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000197 |  | PASS | step 1: test_data/TD-TC-000197.step1.purchase.json; step 2: test_data/TD-TC-000197.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000198 |  | PASS | step 1: test_data/TD-TC-000198.step1.purchase.json; step 2: test_data/TD-TC-000198.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000199 |  | PASS | step 1: test_data/TD-TC-000199.step1.purchase.json; step 2: test_data/TD-TC-000199.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000200 |  | PASS | step 1: test_data/TD-TC-000200.step1.purchase.json; step 2: test_data/TD-TC-000200.step2.timeout-reversal.json; step 3: test_data/TD-TC-000200.step3.timeout-reversal.json; step 4: test_data/TD-TC-000200.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000201 |  | PASS | step 1: test_data/TD-TC-000201.step1.purchase.json; step 2: test_data/TD-TC-000201.step2.reversal.json; step 3: test_data/TD-TC-000201.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000202 |  | PASS | step 1: test_data/TD-TC-000202.step1.purchase.json; step 2: test_data/TD-TC-000202.step2.timeout-reversal.json; step 3: test_data/TD-TC-000202.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000203 |  | PASS | step 1: test_data/TD-TC-000203.step1.purchase.json; step 2: test_data/TD-TC-000203.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000205 |  | PASS | test_data/TD-TC-000205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-000206 |  | PASS | test_data/TD-TC-000206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000526 |  | PASS | test_data/TD-TC-000526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000527 |  | PASS | step 1: test_data/TD-TC-000527.step1.return.json; step 2: test_data/TD-TC-000527.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000528 |  | PASS | step 1: test_data/TD-TC-000528.step1.return.json; step 2: test_data/TD-TC-000528.step2.void-return.json; step 3: test_data/TD-TC-000528.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000529 |  | PASS | step 1: test_data/TD-TC-000529.step1.return.json; step 2: test_data/TD-TC-000529.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000530 |  | PASS | test_data/TD-TC-000530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-000546 |  | PASS | test_data/TD-TC-000546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-000547 |  | PASS | step 1: test_data/TD-TC-000547.step1.return.json; step 2: test_data/TD-TC-000547.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-000548 |  | PASS | step 1: test_data/TD-TC-000548.step1.return.json; step 2: test_data/TD-TC-000548.step2.void-return.json; step 3: test_data/TD-TC-000548.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-000549 |  | PASS | step 1: test_data/TD-TC-000549.step1.return.json; step 2: test_data/TD-TC-000549.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-000550 |  | PASS | test_data/TD-TC-000550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-000541 |  | PASS | test_data/TD-TC-000541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-000542 |  | PASS | step 1: test_data/TD-TC-000542.step1.return.json; step 2: test_data/TD-TC-000542.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-000543 |  | PASS | step 1: test_data/TD-TC-000543.step1.return.json; step 2: test_data/TD-TC-000543.step2.void-return.json; step 3: test_data/TD-TC-000543.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-000544 |  | PASS | step 1: test_data/TD-TC-000544.step1.return.json; step 2: test_data/TD-TC-000544.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-000545 |  | PASS | test_data/TD-TC-000545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000509 |  | PASS | test_data/TD-TC-000509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000510 |  | PASS | step 1: test_data/TD-TC-000510.step1.return.json; step 2: test_data/TD-TC-000510.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000511 |  | PASS | step 1: test_data/TD-TC-000511.step1.return.json; step 2: test_data/TD-TC-000511.step2.void-return.json; step 3: test_data/TD-TC-000511.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000512 |  | PASS | step 1: test_data/TD-TC-000512.step1.return.json; step 2: test_data/TD-TC-000512.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000513 |  | PASS | test_data/TD-TC-000513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000514 |  | PASS | test_data/TD-TC-000514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-000665 |  | PASS | test_data/TD-TC-000665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000515 |  | PASS | test_data/TD-TC-000515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000516 |  | PASS | step 1: test_data/TD-TC-000516.step1.return.json; step 2: test_data/TD-TC-000516.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000517 |  | PASS | step 1: test_data/TD-TC-000517.step1.return.json; step 2: test_data/TD-TC-000517.step2.void-return.json; step 3: test_data/TD-TC-000517.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000518 |  | PASS | step 1: test_data/TD-TC-000518.step1.return.json; step 2: test_data/TD-TC-000518.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000519 |  | PASS | test_data/TD-TC-000519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000520 |  | PASS | test_data/TD-TC-000520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-000659 |  | PASS | test_data/TD-TC-000659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-000536 |  | PASS | test_data/TD-TC-000536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-000537 |  | PASS | step 1: test_data/TD-TC-000537.step1.return.json; step 2: test_data/TD-TC-000537.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-000538 |  | PASS | step 1: test_data/TD-TC-000538.step1.return.json; step 2: test_data/TD-TC-000538.step2.void-return.json; step 3: test_data/TD-TC-000538.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-000539 |  | PASS | step 1: test_data/TD-TC-000539.step1.return.json; step 2: test_data/TD-TC-000539.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-000540 |  | PASS | test_data/TD-TC-000540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-000521 |  | PASS | test_data/TD-TC-000521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-000522 |  | PASS | step 1: test_data/TD-TC-000522.step1.return.json; step 2: test_data/TD-TC-000522.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-000523 |  | PASS | step 1: test_data/TD-TC-000523.step1.return.json; step 2: test_data/TD-TC-000523.step2.void-return.json; step 3: test_data/TD-TC-000523.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-000524 |  | PASS | step 1: test_data/TD-TC-000524.step1.return.json; step 2: test_data/TD-TC-000524.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-000525 |  | PASS | test_data/TD-TC-000525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-000531 |  | PASS | test_data/TD-TC-000531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-000532 |  | PASS | step 1: test_data/TD-TC-000532.step1.return.json; step 2: test_data/TD-TC-000532.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-000533 |  | PASS | step 1: test_data/TD-TC-000533.step1.return.json; step 2: test_data/TD-TC-000533.step2.void-return.json; step 3: test_data/TD-TC-000533.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-000534 |  | PASS | step 1: test_data/TD-TC-000534.step1.return.json; step 2: test_data/TD-TC-000534.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-000535 |  | PASS | test_data/TD-TC-000535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-000660 |  | PASS | test_data/TD-TC-000660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A3284A8 | BUYPASS ATL105 American Express Credit | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-6A3284A8 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 American Express Credit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000401** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000401.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000402** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000402.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000403** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000403.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000403.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000403.step2.cancellation.json`
  - **TC-000404** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000404.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000404.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000404.step2.completion.json`
  - **TC-000405** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000405.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000405.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000405.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000405.step3.reversal.json`
  - **TC-000406** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000406.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000406.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000406.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000406.step3.timeout-reversal.json`
  - **TC-000407** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000407.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000407.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000407.step2.completion.json`
  - **TC-000408** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000408.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000408.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000408.step2.completion.json`
  - **TC-000409** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000409.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000409.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000409.step2.cancellation.json`
  - **TC-000410** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000410.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000410.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000410.step2.split-tender.json`
  - **TC-000411** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000411.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000411.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000411.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000411.step3.cancellation.json`
  - **TC-000412** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000412.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000412.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000412.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000412.step3.totals.json`
  - **TC-000413** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000413.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000413.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000413.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000413.step3.totals.json`
  - **TC-000414** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000414.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000414.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000414.step2.totals.json`
  - **TC-000415** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000415.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000415.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000415.step2.completion.json`
  - **TC-000416** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000416.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000638** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000638.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000639** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000639.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000639.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000639.step2.cancellation.json`
  - **TC-000640** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000640.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000640.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000640.step2.completion.json`
  - **TC-000641** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000641.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000641.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000641.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000641.step3.timeout-reversal.json`
  - **TC-000642** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000642.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000642.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000642.step2.completion.json`
  - **TC-000643** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000643.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000643.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000643.step2.completion.json`
  - **TC-000644** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000644.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000644.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000644.step2.cancellation.json`
  - **TC-000645** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000645.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000645.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000645.step2.split-tender.json`
  - **TC-000646** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe — TC-000646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000646.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000646.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000646.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000646.step3.cancellation.json`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000465** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000465.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000466** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000466.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000467** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000467.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000467.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000467.step2.cancellation.json`
  - **TC-000468** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000468.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000468.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000468.step2.completion.json`
  - **TC-000469** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000469.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000469.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000469.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000469.step3.reversal.json`
  - **TC-000470** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000470.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000470.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000470.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000470.step3.timeout-reversal.json`
  - **TC-000471** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000471.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000471.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000471.step2.completion.json`
  - **TC-000472** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000472.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000472.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000472.step2.completion.json`
  - **TC-000473** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000473.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000473.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000473.step2.cancellation.json`
  - **TC-000474** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000474.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000474.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000474.step2.split-tender.json`
  - **TC-000475** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000475.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000475.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000475.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000475.step3.cancellation.json`
  - **TC-000476** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000476.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000476.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000476.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000476.step3.totals.json`
  - **TC-000477** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000477.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000477.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000477.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000477.step3.totals.json`
  - **TC-000478** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000478.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000478.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000478.step2.totals.json`
  - **TC-000479** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000479.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000479.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000479.step2.completion.json`
  - **TC-000480** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000480.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000647** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000647.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000648** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000648.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000648.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000648.step2.cancellation.json`
  - **TC-000649** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000649.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000649.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000649.step2.completion.json`
  - **TC-000650** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000650.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000650.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000650.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000650.step3.timeout-reversal.json`
  - **TC-000651** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000651.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000651.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000651.step2.completion.json`
  - **TC-000652** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000652.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000652.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000652.step2.completion.json`
  - **TC-000653** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000653.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000653.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000653.step2.cancellation.json`
  - **TC-000654** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000654.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000654.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000654.step2.split-tender.json`
  - **TC-000655** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device — TC-000655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000655.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000655.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000655.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000655.step3.cancellation.json`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000449** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000449.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000450** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000450.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000451** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000451.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000451.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000451.step2.cancellation.json`
  - **TC-000452** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000452.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000452.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000452.step2.completion.json`
  - **TC-000453** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000453.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000453.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000453.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000453.step3.reversal.json`
  - **TC-000454** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000454.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000454.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000454.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000454.step3.timeout-reversal.json`
  - **TC-000455** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000455.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000455.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000455.step2.completion.json`
  - **TC-000456** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000456.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000456.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000456.step2.completion.json`
  - **TC-000457** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000457.step1.auth-only.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000457.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000457.step2.cancellation.json`
  - **TC-000458** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000458.step1.auth-only.json` — 3 segments, 71 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000458.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000458.step2.split-tender.json`
  - **TC-000459** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000459.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000459.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000459.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000459.step3.cancellation.json`
  - **TC-000460** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000460.step1.auth-only.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000460.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000460.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000460.step3.totals.json`
  - **TC-000461** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000461.step1.auth-only.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000461.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000461.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000461.step3.totals.json`
  - **TC-000462** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000462.step1.auth-only.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000462.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000462.step2.totals.json`
  - **TC-000463** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000463.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000463.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000463.step2.completion.json`
  - **TC-000464** — BUYPASS ATL105 American Express Credit Authorization Only – Credential on File — TC-000464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000464.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000347** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000347.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000348** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000348.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000349** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000349.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000349.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000349.step2.cancellation.json`
  - **TC-000350** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000350.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000350.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000350.step2.completion.json`
  - **TC-000351** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000351.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000351.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000351.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000351.step3.reversal.json`
  - **TC-000352** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000352.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000352.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000352.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000352.step3.timeout-reversal.json`
  - **TC-000353** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000353.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000353.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000353.step2.completion.json`
  - **TC-000354** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000354.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000354.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000354.step2.completion.json`
  - **TC-000355** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000355.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000355.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000355.step2.cancellation.json`
  - **TC-000356** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000356.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000356.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000356.step2.split-tender.json`
  - **TC-000357** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000357.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000357.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000357.step2.completion.json`
  - **TC-000358** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000358.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000358.step2.completion.json`
  - **TC-000359** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000359.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000359.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000359.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000359.step3.cancellation.json`
  - **TC-000360** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000360.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000360.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000360.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000360.step3.totals.json`
  - **TC-000361** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000361.step1.auth-only.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000361.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000361.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000361.step3.totals.json`
  - **TC-000362** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000362.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000362.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000362.step2.totals.json`
  - **TC-000363** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000363.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000364** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000364.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000364.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000364.step2.completion.json`
  - **TC-000365** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000365.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000607** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000607.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000608** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000608.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000608.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000608.step2.cancellation.json`
  - **TC-000609** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000609.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000609.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000609.step2.completion.json`
  - **TC-000610** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000610.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000610.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000610.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000610.step3.timeout-reversal.json`
  - **TC-000611** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000611.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000611.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000611.step2.completion.json`
  - **TC-000612** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000612.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000612.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000612.step2.completion.json`
  - **TC-000613** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000613.step1.auth-only.json` — 5 segments, 84 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000613.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000613.step2.cancellation.json`
  - **TC-000614** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000614.step1.auth-only.json` — 5 segments, 95 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000614.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000614.step2.split-tender.json`
  - **TC-000615** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000615.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000615.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000615.step2.completion.json`
  - **TC-000616** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000616.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000616.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000616.step2.completion.json`
  - **TC-000617** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip — TC-000617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000617.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000617.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000617.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000617.step3.cancellation.json`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000366** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000366.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000367** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000367.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000368** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000368.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000368.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000368.step2.cancellation.json`
  - **TC-000369** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000369.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000369.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000369.step2.completion.json`
  - **TC-000370** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000370.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000370.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000370.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000370.step3.reversal.json`
  - **TC-000371** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000371.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000371.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000371.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000371.step3.timeout-reversal.json`
  - **TC-000372** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000372.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000372.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000372.step2.completion.json`
  - **TC-000373** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000373.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000373.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000373.step2.completion.json`
  - **TC-000374** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000374.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000374.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000374.step2.cancellation.json`
  - **TC-000375** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000375.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000375.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000375.step2.split-tender.json`
  - **TC-000376** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000376.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000376.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000376.step2.completion.json`
  - **TC-000377** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000377.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000377.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000377.step2.completion.json`
  - **TC-000378** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000378.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000378.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000378.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000378.step3.cancellation.json`
  - **TC-000379** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000379.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000379.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000379.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000379.step3.totals.json`
  - **TC-000380** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000380.step1.auth-only.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000380.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000380.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000380.step3.totals.json`
  - **TC-000381** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000381.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000381.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000381.step2.totals.json`
  - **TC-000382** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000382.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000383** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000383.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000383.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000383.step2.completion.json`
  - **TC-000384** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000384.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000658** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000658.json` — 4 segments, 31 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-000664** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000664.json` — 4 segments, 33 elements (11 provisional, 0 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000618** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000618.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000619** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000619.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000619.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000619.step2.cancellation.json`
  - **TC-000620** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000620.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000620.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000620.step2.completion.json`
  - **TC-000621** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000621.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000621.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000621.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000621.step3.timeout-reversal.json`
  - **TC-000622** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000622.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000622.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000622.step2.completion.json`
  - **TC-000623** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000623.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000623.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000623.step2.completion.json`
  - **TC-000624** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000624.step1.auth-only.json` — 5 segments, 84 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000624.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000624.step2.cancellation.json`
  - **TC-000625** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000625.step1.auth-only.json` — 5 segments, 95 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000625.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000625.step2.split-tender.json`
  - **TC-000626** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000626.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000626.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000626.step2.completion.json`
  - **TC-000627** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000627.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000627.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000627.step2.completion.json`
  - **TC-000628** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip — TC-000628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000628.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000628.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000628.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000628.step3.cancellation.json`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000433** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000433.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000434** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000434.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000435** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000435.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000435.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000435.step2.cancellation.json`
  - **TC-000436** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000436.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000436.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000436.step2.completion.json`
  - **TC-000437** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000437.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000437.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000437.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000437.step3.reversal.json`
  - **TC-000438** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000438.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000438.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000438.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000438.step3.timeout-reversal.json`
  - **TC-000439** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000439.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000439.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000439.step2.completion.json`
  - **TC-000440** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000440.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000440.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000440.step2.completion.json`
  - **TC-000441** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000441.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000441.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000441.step2.cancellation.json`
  - **TC-000442** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000442.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000442.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000442.step2.split-tender.json`
  - **TC-000443** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000443.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000443.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000443.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000443.step3.cancellation.json`
  - **TC-000444** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000444.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000444.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000444.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000444.step3.totals.json`
  - **TC-000445** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000445.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000445.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000445.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000445.step3.totals.json`
  - **TC-000446** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000446.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000446.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000446.step2.totals.json`
  - **TC-000447** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000447.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000447.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000447.step2.completion.json`
  - **TC-000448** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback — TC-000448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000448.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000385** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000385.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000386** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000386.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000387** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000387.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000387.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000387.step2.cancellation.json`
  - **TC-000388** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000388.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000388.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000388.step2.completion.json`
  - **TC-000389** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000389.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000389.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000389.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000389.step3.reversal.json`
  - **TC-000390** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000390.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000390.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000390.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000390.step3.timeout-reversal.json`
  - **TC-000391** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000391.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000391.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000391.step2.completion.json`
  - **TC-000392** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000392.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000392.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000392.step2.completion.json`
  - **TC-000393** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000393.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000393.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000393.step2.cancellation.json`
  - **TC-000394** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000394.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000394.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000394.step2.split-tender.json`
  - **TC-000395** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000395.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000395.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000395.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000395.step3.cancellation.json`
  - **TC-000396** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000396.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000396.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000396.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000396.step3.totals.json`
  - **TC-000397** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000397.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000397.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000397.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000397.step3.totals.json`
  - **TC-000398** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000398.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000398.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000398.step2.totals.json`
  - **TC-000399** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000399.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000399.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000399.step2.completion.json`
  - **TC-000400** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000400.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000629** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000629.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000630** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000630.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000630.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000630.step2.cancellation.json`
  - **TC-000631** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000631.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000631.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000631.step2.completion.json`
  - **TC-000632** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000632.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000632.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000632.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000632.step3.timeout-reversal.json`
  - **TC-000633** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000633.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000633.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000633.step2.completion.json`
  - **TC-000634** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000634.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000634.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000634.step2.completion.json`
  - **TC-000635** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000635.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000635.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000635.step2.cancellation.json`
  - **TC-000636** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000636.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000636.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000636.step2.split-tender.json`
  - **TC-000637** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe — TC-000637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000637.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000637.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000637.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000637.step3.cancellation.json`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000417** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000417.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000418** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000418.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000419** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000419.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000419.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000419.step2.cancellation.json`
  - **TC-000420** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000420.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000420.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000420.step2.completion.json`
  - **TC-000421** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000421.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000421.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000421.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-000421.step3.reversal.json`
  - **TC-000422** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000422.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000422.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000422.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000422.step3.timeout-reversal.json`
  - **TC-000423** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000423.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000423.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000423.step2.completion.json`
  - **TC-000424** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000424.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000424.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000424.step2.completion.json`
  - **TC-000425** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000425.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000425.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000425.step2.cancellation.json`
  - **TC-000426** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000426.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000426.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-000426.step2.split-tender.json`
  - **TC-000427** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000427.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000427.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000427.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000427.step3.cancellation.json`
  - **TC-000428** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000428.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000428.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000428.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000428.step3.totals.json`
  - **TC-000429** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000429.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000429.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000429.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000429.step3.totals.json`
  - **TC-000430** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000430.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000430.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000430.step2.totals.json`
  - **TC-000431** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000431.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-000431.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-000431.step2.completion.json`
  - **TC-000432** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed — TC-000432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000432.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000562** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe — TC-000562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000562.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000563** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe — TC-000563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000563.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000563.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000563.step2.totals.json`
  - **TC-000564** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe — TC-000564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000564.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000574** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-000574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000574.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000575** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-000575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000575.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000575.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000575.step2.totals.json`
  - **TC-000576** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-000576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000576.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 American Express Credit Balance Inquiry – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000571** — BUYPASS ATL105 American Express Credit Balance Inquiry – Credential on File — TC-000571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000571.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000572** — BUYPASS ATL105 American Express Credit Balance Inquiry – Credential on File — TC-000572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000572.step1.balance-inquiry.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 064` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000572.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000572.step2.totals.json`
  - **TC-000573** — BUYPASS ATL105 American Express Credit Balance Inquiry – Credential on File — TC-000573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000573.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000551** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip — TC-000551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000551.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000552** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip — TC-000552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000552.step1.balance-inquiry.json` — 5 segments, 56 elements (22 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000552.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000552.step2.totals.json`
  - **TC-000553** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip — TC-000553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000553.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000554** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip — TC-000554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000554.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000555** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip — TC-000555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000555.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000556** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip — TC-000556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000556.step1.balance-inquiry.json` — 5 segments, 56 elements (22 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000556.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000556.step2.totals.json`
  - **TC-000557** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip — TC-000557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000557.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000558** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip — TC-000558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000558.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000662** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip — TC-000662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000662.json` — 4 segments, 31 elements (10 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000568** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback — TC-000568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000568.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000569** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback — TC-000569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000569.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000569.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000569.step2.totals.json`
  - **TC-000570** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback — TC-000570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000570.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000559** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe — TC-000559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000559.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000560** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe — TC-000560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000560.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000560.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000560.step2.totals.json`
  - **TC-000561** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe — TC-000561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000561.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000565** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed — TC-000565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000565.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-000566** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed — TC-000566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000566.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-000566.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000566.step2.totals.json`
  - **TC-000567** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed — TC-000567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000567.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 106` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000498** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000498.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000499** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000499.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000500** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000500.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000500.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000500.step2.cancellation.json`
  - **TC-000501** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000501.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000501.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-000501.step2.completion.json`
  - **TC-000502** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000502.step1.moto-auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000502.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000502.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000502.step3.cancellation.json`
  - **TC-000503** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000503.step1.moto-auth-only.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000503.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000503.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000503.step3.totals.json`
  - **TC-000504** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000504.step1.moto-auth-only.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000504.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-000504.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000504.step3.totals.json`
  - **TC-000505** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000505.step1.moto-auth-only.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000505.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000505.step2.totals.json`
  - **TC-000506** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000506.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000506.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-000506.step2.completion.json`
  - **TC-000507** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000507.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000508** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File — TC-000508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000508.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000481** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000481.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000482** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000482.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000483** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000483.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000483.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000483.step2.cancellation.json`
  - **TC-000484** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000484.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000484.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-000484.step2.completion.json`
  - **TC-000485** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000485.step1.moto-auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000485.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000485.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-000485.step3.cancellation.json`
  - **TC-000486** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000486.step1.moto-auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000486.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-000486.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000486.step3.totals.json`
  - **TC-000487** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000487.step1.moto-auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000487.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-000487.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000487.step3.totals.json`
  - **TC-000488** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000488.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000488.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000488.step2.totals.json`
  - **TC-000489** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000489.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-000489.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-000489.step2.completion.json`
  - **TC-000490** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000490.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000491** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000491.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000492** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000492.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000493** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000493.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000494** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000494.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000495** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000495.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000496** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000496.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000497** — BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed — TC-000497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000497.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000337** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000337.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000338** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000338.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000338.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-000338.step2.moto-reversal.json`
  - **TC-000339** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000339.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000339.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000339.step2.timeout-reversal.json`
  - **TC-000340** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000340.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000340.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000340.step2.timeout-reversal.json`
  - **TC-000341** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000341.step1.moto-purchase.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000341.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000341.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000341.step3.moto-purchase.json`
  - **TC-000342** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000342.step1.moto-purchase.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000342.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-000342.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000342.step3.totals.json`
  - **TC-000343** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000343.step1.moto-purchase.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000343.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000343.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000343.step3.totals.json`
  - **TC-000344** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000344.step1.moto-purchase.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000344.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000344.step2.totals.json`
  - **TC-000345** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000345.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000346** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File — TC-000346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000346.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000327** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000327.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000328** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000328.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000328.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-000328.step2.moto-reversal.json`
  - **TC-000329** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000329.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000329.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000329.step2.timeout-reversal.json`
  - **TC-000330** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000330.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000330.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000330.step2.timeout-reversal.json`
  - **TC-000331** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000331.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000331.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000331.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000331.step3.moto-purchase.json`
  - **TC-000332** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000332.step1.moto-purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000332.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-000332.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000332.step3.totals.json`
  - **TC-000333** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000333.step1.moto-purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000333.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000333.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000333.step3.totals.json`
  - **TC-000334** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000334.step1.moto-purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-000334.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000334.step2.totals.json`
  - **TC-000335** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000335.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000336** — BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed — TC-000336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000336.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000132** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000132.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000134** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000134.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000135** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000135.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000136** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000136.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000137** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000137.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000139** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000139.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000140** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000140.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000146** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000146.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000147** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000147.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000148** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000148.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000149** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000149.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000150** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000150.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000151** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000151.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000152** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000152.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000153** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000153.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000154** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000154.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
  - **TC-000155** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000155.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000155.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000155.step2.reversal.json`
  - **TC-000156** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000156.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000156.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000156.step2.timeout-reversal.json`
  - **TC-000157** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000157.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000157.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000157.step2.void.json`
  - **TC-000158** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000158.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000158.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000158.step2.timeout-reversal.json`
  - **TC-000159** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000159.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000159.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000159.step2.split-tender.json`
  - **TC-000160** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000160.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000160.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000160.step2.timeout-reversal.json`
  - **TC-000161** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000161.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000161.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000161.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000161.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000161.step4.timeout-reversal.json`
  - **TC-000162** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000162.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000162.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000162.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000162.step3.totals.json`
  - **TC-000163** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000163.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000163.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000163.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000163.step3.totals.json`
  - **TC-000164** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000164.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000164.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000164.step2.totals.json`
  - **TC-000166** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000166.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000167** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000167.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000595** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000595.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000597** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000597 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-000597 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-000598** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000598.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000598.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000598.step2.timeout-reversal.json`
  - **TC-000600** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000600.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000287** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000287.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000289** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000289.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000290** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000290.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000291** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000291.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000292** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000292.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000294** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000294.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000295** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000295.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000301** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000301.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000302** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000302.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000303** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000303.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000304** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000304.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000305** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000305.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000306** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000306.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000307** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000307 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-000307 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-000308** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000308.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000309** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000309.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000310** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000310.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000311** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000311.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000311.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000311.step2.reversal.json`
  - **TC-000312** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000312.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000312.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000312.step2.timeout-reversal.json`
  - **TC-000313** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000313.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000313.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000313.step2.void.json`
  - **TC-000314** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000314.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000314.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000314.step2.timeout-reversal.json`
  - **TC-000315** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000315.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000315.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000315.step2.split-tender.json`
  - **TC-000316** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000316.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000316.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000316.step2.timeout-reversal.json`
  - **TC-000317** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000317.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000317.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000317.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000317.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000317.step4.timeout-reversal.json`
  - **TC-000318** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000318.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000318.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000318.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000318.step3.totals.json`
  - **TC-000319** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000319.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000319.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000319.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000319.step3.totals.json`
  - **TC-000320** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000320.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000320.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000320.step2.totals.json`
  - **TC-000322** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000322.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000323** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000323.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000601** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000601.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000603** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000603 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-000603 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-000604** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000604.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000604.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000604.step2.timeout-reversal.json`
  - **TC-000606** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-000606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000606.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000249** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000249.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000251** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000251.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000252** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000252.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000253** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000253.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000254** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000254.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000256** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000256.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000257** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000257.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000263** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000263.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000264** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000264.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000265** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000265.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000266** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000266.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000267** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000267.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000268** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000268.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000269** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000269.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000270** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000270.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000271** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000271.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000271.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000271.step2.reversal.json`
  - **TC-000272** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000272.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000272.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000272.step2.timeout-reversal.json`
  - **TC-000273** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000273.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000273.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000273.step2.void.json`
  - **TC-000274** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000274.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000274.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000274.step2.timeout-reversal.json`
  - **TC-000275** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000275.step1.purchase.json` — 3 segments, 71 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000275.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000275.step2.split-tender.json`
  - **TC-000276** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000276.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000276.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000276.step2.timeout-reversal.json`
  - **TC-000277** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000277.step1.purchase.json` — 3 segments, 144 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000277.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000277.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000277.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000277.step4.timeout-reversal.json`
  - **TC-000278** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000278.step1.purchase.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000278.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000278.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000278.step3.totals.json`
  - **TC-000279** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000279.step1.purchase.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000279.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000279.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000279.step3.totals.json`
  - **TC-000280** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000280.step1.purchase.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000280.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000280.step2.totals.json`
  - **TC-000282** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000282.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000283** — BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File — TC-000283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000283.json` — 3 segments, 39 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000001** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000001.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000002** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000002.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000003** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000003.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000004** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000004.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000005** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000005.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000006** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000006.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000007** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000007.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000008** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000008.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000009** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000009.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000010** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000010.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000011** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000011.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000012** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000012.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000013** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000013.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000014** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000014.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000015** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000015.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000016** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000016.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000017** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000017.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000018** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000018.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000019** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000019.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000020** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000020.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000021** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000021.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000022** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000022.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000023** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000023.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000024** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000024.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000025** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000025.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000026** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000026.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000026.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000026.step2.reversal.json`
  - **TC-000027** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000027.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000027.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000027.step2.timeout-reversal.json`
  - **TC-000028** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000028.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000028.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000028.step2.void.json`
  - **TC-000029** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000029.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000029.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000029.step2.timeout-reversal.json`
  - **TC-000030** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000030.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000030.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000030.step2.split-tender.json`
  - **TC-000031** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000031.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000031.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000031.step2.timeout-reversal.json`
  - **TC-000032** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000032.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000032.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000032.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000032.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000032.step4.timeout-reversal.json`
  - **TC-000033** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000033.step1.purchase.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000033.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000033.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000033.step3.totals.json`
  - **TC-000034** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000034.step1.purchase.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000034.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000034.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000034.step3.totals.json`
  - **TC-000035** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000035.step1.purchase.json` — 5 segments, 56 elements (22 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000035.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000035.step2.totals.json`
  - **TC-000036** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000036.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000037** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000037.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000038** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000038.json` — 4 segments, 42 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000039** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000039.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000040** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000040.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000041** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000041.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000663** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000663.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000656** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000656.json` — 5 segments, 51 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000577** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000577.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000578** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000578.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000579** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000579 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-000579 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-000580** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000580.step1.purchase.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000580.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000580.step2.timeout-reversal.json`
  - **TC-000581** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000581.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000582** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip — TC-000582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000582.json` — 5 segments, 51 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000042** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000042.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000043** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000043.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000044** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000044.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000045** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000045.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000046** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000046.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000047** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000047.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000048** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000048.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000049** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000049.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000050** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000050.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000051** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000051.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000052** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000052.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000053** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000053.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000054** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000054.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000055** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000055.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000056** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000056.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000057** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000057.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000058** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000058.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000059** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000059.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000060** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000060.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000061** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000061.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000062** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000062.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000063** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000063.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000064** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000064.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000065** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000065.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000066** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000066.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000066.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000066.step2.reversal.json`
  - **TC-000067** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000067.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000067.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000067.step2.timeout-reversal.json`
  - **TC-000068** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000068.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000068.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000068.step2.void.json`
  - **TC-000069** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000069.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000069.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000069.step2.timeout-reversal.json`
  - **TC-000070** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000070.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000070.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000070.step2.split-tender.json`
  - **TC-000071** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000071.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000071.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000071.step2.timeout-reversal.json`
  - **TC-000072** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000072.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000072.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000072.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000072.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000072.step4.timeout-reversal.json`
  - **TC-000073** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000073.step1.purchase.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000073.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000073.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000073.step3.totals.json`
  - **TC-000074** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000074.step1.purchase.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000074.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000074.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000074.step3.totals.json`
  - **TC-000075** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000075.step1.purchase.json` — 5 segments, 56 elements (22 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000075.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000075.step2.totals.json`
  - **TC-000076** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000076.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000077** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000077.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000078** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000078.json` — 4 segments, 42 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000079** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000079.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000080** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000080.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000081** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000081.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000661** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000661.json` — 4 segments, 32 elements (10 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 069` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000657** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000657.json` — 5 segments, 51 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000583** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000583.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000584** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000584.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000585** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000585 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-000585 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-000586** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000586.step1.purchase.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000586.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000586.step2.timeout-reversal.json`
  - **TC-000587** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000587.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000588** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip — TC-000588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000588.json` — 5 segments, 51 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000210** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000210.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000212** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000212.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000213** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000213.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000214** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000214.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000215** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000215.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000217** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000217.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000218** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000218.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000224** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000224.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000225** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000225.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000226** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000226.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000227** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000227.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000228** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000228.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000229** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000229.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000230** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000230.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000231** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000231.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000232** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000232.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000233** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000233.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000233.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000233.step2.reversal.json`
  - **TC-000234** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000234.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000234.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000234.step2.timeout-reversal.json`
  - **TC-000235** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000235.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000235.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000235.step2.void.json`
  - **TC-000236** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000236.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000236.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000236.step2.timeout-reversal.json`
  - **TC-000237** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000237.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000237.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000237.step2.split-tender.json`
  - **TC-000238** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000238.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000238.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000238.step2.timeout-reversal.json`
  - **TC-000239** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000239.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000239.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000239.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000239.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000239.step4.timeout-reversal.json`
  - **TC-000240** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000240.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000240.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000240.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000240.step3.totals.json`
  - **TC-000241** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000241.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000241.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000241.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000241.step3.totals.json`
  - **TC-000242** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000242.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000242.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000242.step2.totals.json`
  - **TC-000244** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000244.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000245** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback — TC-000245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000245.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000082** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000082.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000084** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000084.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000085** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000085.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000086** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000086.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000087** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000087.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000089** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000089.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000090** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000090.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000096** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000096.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000097** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000097.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000098** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000098.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000099** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000099.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000100** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000100.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000101** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000101.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000102** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000102.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000103** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000103.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000104** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000104.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000105** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000105.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000106** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000106.json` — 3 segments, 27 elements (9 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000107** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000107.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
  - **TC-000108** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000108.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000108.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000108.step2.reversal.json`
  - **TC-000109** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000109.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000109.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000109.step2.timeout-reversal.json`
  - **TC-000110** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000110.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000110.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000110.step2.void.json`
  - **TC-000111** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000111.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000111.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000111.step2.timeout-reversal.json`
  - **TC-000112** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000112.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000112.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000112.step2.split-tender.json`
  - **TC-000113** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000113.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000113.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000113.step2.timeout-reversal.json`
  - **TC-000114** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000114.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000114.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000114.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000114.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000114.step4.timeout-reversal.json`
  - **TC-000115** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000115.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000115.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000115.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000115.step3.totals.json`
  - **TC-000116** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000116.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000116.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000116.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000116.step3.totals.json`
  - **TC-000117** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000117.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000117.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000117.step2.totals.json`
  - **TC-000119** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000119.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000120** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000120.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000124** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000124.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000131** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000131.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000589** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000589.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-000591** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000591 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-000591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-000592** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000592.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000592.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000592.step2.timeout-reversal.json`
  - **TC-000594** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe — TC-000594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000594.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000171** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000171.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000173** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000173.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000174** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000174.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000175** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000175.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000176** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000176.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000178** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000178.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000179** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000179.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000185** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000185.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000186** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000186.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000187** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000187.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000188** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000188.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000189** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000189.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000190** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000190.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000191** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000191.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000192** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000192.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000193** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000193.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000194** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000194.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000194.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000194.step2.reversal.json`
  - **TC-000195** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000195.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000195.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000195.step2.timeout-reversal.json`
  - **TC-000196** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000196.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000196.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000196.step2.void.json`
  - **TC-000197** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000197.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000197.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000197.step2.timeout-reversal.json`
  - **TC-000198** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000198.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000198.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000198.step2.split-tender.json`
  - **TC-000199** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000199.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000199.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000199.step2.timeout-reversal.json`
  - **TC-000200** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000200.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000200.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000200.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000200.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000200.step4.timeout-reversal.json`
  - **TC-000201** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000201.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000201.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000201.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000201.step3.totals.json`
  - **TC-000202** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000202.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000202.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000202.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000202.step3.totals.json`
  - **TC-000203** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000203.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000203.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000203.step2.totals.json`
  - **TC-000205** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000205.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000206** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed — TC-000206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000206.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000526** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe — TC-000526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000526.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000527** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe — TC-000527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000527.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000527.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000527.step2.void-return.json`
  - **TC-000528** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe — TC-000528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000528.step1.return.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000528.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000528.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000528.step3.totals.json`
  - **TC-000529** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe — TC-000529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000529.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000529.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000529.step2.totals.json`
  - **TC-000530** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe — TC-000530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000530.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000546** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device — TC-000546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000546.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000547** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device — TC-000547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000547.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000547.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000547.step2.void-return.json`
  - **TC-000548** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device — TC-000548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000548.step1.return.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000548.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000548.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000548.step3.totals.json`
  - **TC-000549** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device — TC-000549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000549.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000549.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000549.step2.totals.json`
  - **TC-000550** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device — TC-000550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000550.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CREDENTIAL_ON_FILE** — BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000541** — BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File — TC-000541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000541.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000542** — BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File — TC-000542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000542.step1.return.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000542.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000542.step2.void-return.json`
  - **TC-000543** — BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File — TC-000543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000543.step1.return.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000543.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000543.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000543.step3.totals.json`
  - **TC-000544** — BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File — TC-000544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000544.step1.return.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000544.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000544.step2.totals.json`
  - **TC-000545** — BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File — TC-000545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000545.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000509** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000509.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000510** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000510.step1.return.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000510.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000510.step2.void-return.json`
  - **TC-000511** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000511.step1.return.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000511.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000511.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000511.step3.totals.json`
  - **TC-000512** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000512.step1.return.json` — 5 segments, 56 elements (22 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000512.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000512.step2.totals.json`
  - **TC-000513** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000513.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000514** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000514.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000665** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip — TC-000665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000665.json` — 4 segments, 33 elements (11 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000515** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000515.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000516** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000516.step1.return.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000516.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000516.step2.void-return.json`
  - **TC-000517** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000517.step1.return.json` — 5 segments, 83 elements (31 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000517.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000517.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000517.step3.totals.json`
  - **TC-000518** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000518.step1.return.json` — 5 segments, 56 elements (22 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000518.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000518.step2.totals.json`
  - **TC-000519** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000519.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000520** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000520.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000659** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip — TC-000659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000659.json` — 4 segments, 32 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000536** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback — TC-000536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000536.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000537** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback — TC-000537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000537.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000537.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000537.step2.void-return.json`
  - **TC-000538** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback — TC-000538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000538.step1.return.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000538.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000538.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000538.step3.totals.json`
  - **TC-000539** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback — TC-000539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000539.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000539.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000539.step2.totals.json`
  - **TC-000540** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback — TC-000540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000540.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000521** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe — TC-000521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000521.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
  - **TC-000522** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe — TC-000522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000522.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000522.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000522.step2.void-return.json`
  - **TC-000523** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe — TC-000523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000523.step1.return.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000523.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000523.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000523.step3.totals.json`
  - **TC-000524** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe — TC-000524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000524.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 120` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000524.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000524.step2.totals.json`
  - **TC-000525** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe — TC-000525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000525.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 120` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000531** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed — TC-000531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000531.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000532** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed — TC-000532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000532.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000532.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000532.step2.void-return.json`
  - **TC-000533** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed — TC-000533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000533.step1.return.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000533.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-000533.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000533.step3.totals.json`
  - **TC-000534** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed — TC-000534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000534.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 109` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-000534.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000534.step2.totals.json`
  - **TC-000535** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed — TC-000535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000535.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 109` (spec_derived, pNone)
  - **TC-000660** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed — TC-000660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000660.json` — 3 segments, 19 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 076` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-000307`
- `TC-000579`
- `TC-000585`
- `TC-000591`
- `TC-000597`
- `TC-000603`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
