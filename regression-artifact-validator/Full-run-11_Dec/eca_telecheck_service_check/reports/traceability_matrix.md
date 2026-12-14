# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-58fd38e3a8` · Filter `full-atl105` · Selection `{"network": ["ECA_TELECHECK_SERVICE"], "platform": ["BUYPASS"], "program": ["CHECK"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:24:36.656229+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:24:38.100649+00:00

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
| Total scenarios / test cases | 60 / 106 |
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
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005579 |  | PASS | test_data/TD-TC-005579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005580 |  | PASS | step 1: test_data/TD-TC-005580.step1.auth-only.json; step 2: test_data/TD-TC-005580.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005581 |  | PASS | step 1: test_data/TD-TC-005581.step1.auth-only.json; step 2: test_data/TD-TC-005581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005582 |  | PASS | step 1: test_data/TD-TC-005582.step1.auth-only.json; step 2: test_data/TD-TC-005582.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005583 |  | PASS | step 1: test_data/TD-TC-005583.step1.auth-only.json; step 2: test_data/TD-TC-005583.step2.completion.json; step 3: test_data/TD-TC-005583.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005584 |  | PASS | step 1: test_data/TD-TC-005584.step1.auth-only.json; step 2: test_data/TD-TC-005584.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005585 |  | PASS | step 1: test_data/TD-TC-005585.step1.auth-only.json; step 2: test_data/TD-TC-005585.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005586 |  | PASS | test_data/TD-TC-005586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005595 |  | PASS | test_data/TD-TC-005595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005596 |  | PASS | step 1: test_data/TD-TC-005596.step1.auth-only.json; step 2: test_data/TD-TC-005596.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005597 |  | PASS | step 1: test_data/TD-TC-005597.step1.auth-only.json; step 2: test_data/TD-TC-005597.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005598 |  | PASS | step 1: test_data/TD-TC-005598.step1.auth-only.json; step 2: test_data/TD-TC-005598.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005599 |  | PASS | step 1: test_data/TD-TC-005599.step1.auth-only.json; step 2: test_data/TD-TC-005599.step2.completion.json; step 3: test_data/TD-TC-005599.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005600 |  | PASS | step 1: test_data/TD-TC-005600.step1.auth-only.json; step 2: test_data/TD-TC-005600.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005601 |  | PASS | step 1: test_data/TD-TC-005601.step1.auth-only.json; step 2: test_data/TD-TC-005601.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005602 |  | PASS | test_data/TD-TC-005602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005606 |  | PASS | test_data/TD-TC-005606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005571 |  | PASS | test_data/TD-TC-005571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005572 |  | PASS | step 1: test_data/TD-TC-005572.step1.auth-only.json; step 2: test_data/TD-TC-005572.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005573 |  | PASS | step 1: test_data/TD-TC-005573.step1.auth-only.json; step 2: test_data/TD-TC-005573.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005574 |  | PASS | step 1: test_data/TD-TC-005574.step1.auth-only.json; step 2: test_data/TD-TC-005574.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005575 |  | PASS | step 1: test_data/TD-TC-005575.step1.auth-only.json; step 2: test_data/TD-TC-005575.step2.completion.json; step 3: test_data/TD-TC-005575.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005576 |  | PASS | step 1: test_data/TD-TC-005576.step1.auth-only.json; step 2: test_data/TD-TC-005576.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005577 |  | PASS | step 1: test_data/TD-TC-005577.step1.auth-only.json; step 2: test_data/TD-TC-005577.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005587 |  | PASS | test_data/TD-TC-005587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005588 |  | PASS | step 1: test_data/TD-TC-005588.step1.auth-only.json; step 2: test_data/TD-TC-005588.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005589 |  | PASS | step 1: test_data/TD-TC-005589.step1.auth-only.json; step 2: test_data/TD-TC-005589.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005590 |  | PASS | step 1: test_data/TD-TC-005590.step1.auth-only.json; step 2: test_data/TD-TC-005590.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005591 |  | PASS | step 1: test_data/TD-TC-005591.step1.auth-only.json; step 2: test_data/TD-TC-005591.step2.completion.json; step 3: test_data/TD-TC-005591.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005592 |  | PASS | step 1: test_data/TD-TC-005592.step1.auth-only.json; step 2: test_data/TD-TC-005592.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005593 |  | PASS | step 1: test_data/TD-TC-005593.step1.auth-only.json; step 2: test_data/TD-TC-005593.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005594 |  | PASS | test_data/TD-TC-005594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-005603 |  | PASS | test_data/TD-TC-005603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-005605 |  | PASS | test_data/TD-TC-005605.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005492 |  | PASS | test_data/TD-TC-005492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005494 |  | PASS | test_data/TD-TC-005494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005495 |  | PASS | test_data/TD-TC-005495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005496 |  | PASS | test_data/TD-TC-005496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005498 |  | PASS | test_data/TD-TC-005498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005499 |  | PASS | test_data/TD-TC-005499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005504 |  | PASS | test_data/TD-TC-005504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005505 |  | PASS | test_data/TD-TC-005505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005506 |  | PASS | test_data/TD-TC-005506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005509 |  | PASS | test_data/TD-TC-005509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005510 |  | PASS | step 1: test_data/TD-TC-005510.step1.purchase.json; step 2: test_data/TD-TC-005510.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005511 |  | PASS | step 1: test_data/TD-TC-005511.step1.purchase.json; step 2: test_data/TD-TC-005511.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005514 |  | PASS | test_data/TD-TC-005514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005515 |  | PASS | test_data/TD-TC-005515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005517 |  | PASS | test_data/TD-TC-005517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005604 |  | PASS | test_data/TD-TC-005604.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005545 |  | PASS | test_data/TD-TC-005545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005547 |  | PASS | test_data/TD-TC-005547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005548 |  | PASS | test_data/TD-TC-005548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005549 |  | PASS | test_data/TD-TC-005549.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005551 |  | PASS | test_data/TD-TC-005551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005552 |  | PASS | test_data/TD-TC-005552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005557 |  | PASS | test_data/TD-TC-005557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005558 |  | PASS | test_data/TD-TC-005558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005559 |  | PASS | test_data/TD-TC-005559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005562 |  | PASS | test_data/TD-TC-005562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005563 |  | PASS | step 1: test_data/TD-TC-005563.step1.purchase.json; step 2: test_data/TD-TC-005563.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005564 |  | PASS | step 1: test_data/TD-TC-005564.step1.purchase.json; step 2: test_data/TD-TC-005564.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005567 |  | PASS | test_data/TD-TC-005567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005568 |  | PASS | test_data/TD-TC-005568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005570 |  | PASS | test_data/TD-TC-005570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005455 |  | PASS | test_data/TD-TC-005455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005457 |  | PASS | test_data/TD-TC-005457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005458 |  | PASS | test_data/TD-TC-005458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005459 |  | PASS | test_data/TD-TC-005459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005461 |  | PASS | test_data/TD-TC-005461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005462 |  | PASS | test_data/TD-TC-005462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005467 |  | PASS | test_data/TD-TC-005467.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005468 |  | PASS | test_data/TD-TC-005468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005469 |  | PASS | test_data/TD-TC-005469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005470 |  | PASS | test_data/TD-TC-005470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005473 |  | PASS | test_data/TD-TC-005473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005474 |  | PASS | test_data/TD-TC-005474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005475 |  | PASS | test_data/TD-TC-005475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005476 |  | PASS | step 1: test_data/TD-TC-005476.step1.purchase.json; step 2: test_data/TD-TC-005476.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005477 |  | PASS | step 1: test_data/TD-TC-005477.step1.purchase.json; step 2: test_data/TD-TC-005477.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005481 |  | PASS | test_data/TD-TC-005481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005483 |  | PASS | test_data/TD-TC-005483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005484 |  | PASS | test_data/TD-TC-005484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005485 |  | PASS | test_data/TD-TC-005485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005486 |  | PASS | test_data/TD-TC-005486.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005487 |  | PASS | test_data/TD-TC-005487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005488 |  | PASS | test_data/TD-TC-005488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005489 |  | PASS | test_data/TD-TC-005489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005490 |  | PASS | test_data/TD-TC-005490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005491 |  | PASS | test_data/TD-TC-005491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005518 |  | PASS | test_data/TD-TC-005518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005520 |  | PASS | test_data/TD-TC-005520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005521 |  | PASS | test_data/TD-TC-005521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005522 |  | PASS | test_data/TD-TC-005522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005524 |  | PASS | test_data/TD-TC-005524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005525 |  | PASS | test_data/TD-TC-005525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005530 |  | PASS | test_data/TD-TC-005530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005531 |  | PASS | test_data/TD-TC-005531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005532 |  | PASS | test_data/TD-TC-005532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005535 |  | PASS | test_data/TD-TC-005535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005536 |  | PASS | test_data/TD-TC-005536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005537 |  | PASS | step 1: test_data/TD-TC-005537.step1.purchase.json; step 2: test_data/TD-TC-005537.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005538 |  | PASS | step 1: test_data/TD-TC-005538.step1.purchase.json; step 2: test_data/TD-TC-005538.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005541 |  | PASS | test_data/TD-TC-005541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005542 |  | PASS | test_data/TD-TC-005542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-005544 |  | PASS | test_data/TD-TC-005544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-0CA61F2D | BUYPASS ATL105 ECA/ TeleCheck Service Check | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-0CA61F2D — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 ECA/ TeleCheck Service Check
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005579** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005579.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005580** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005580.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005580.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005580.step2.completion.json`
  - **TC-005581** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005581.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005581.step2.completion.json`
  - **TC-005582** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005582.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005582.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005582.step2.completion.json`
  - **TC-005583** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005583.step1.auth-only.json` — 6 segments, 97 elements (35 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005583.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005583.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005583.step3.totals.json`
  - **TC-005584** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005584.step1.auth-only.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005584.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005584.step2.totals.json`
  - **TC-005585** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005585.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005585.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005585.step2.completion.json`
  - **TC-005586** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe — TC-005586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005586.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005595** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005595.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005596** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005596.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005596.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005596.step2.completion.json`
  - **TC-005597** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005597.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005597.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005597.step2.completion.json`
  - **TC-005598** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005598.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005598.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005598.step2.completion.json`
  - **TC-005599** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005599.step1.auth-only.json` — 6 segments, 97 elements (35 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005599.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005599.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005599.step3.totals.json`
  - **TC-005600** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005600.step1.auth-only.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005600.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005600.step2.totals.json`
  - **TC-005601** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005601.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005601.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005601.step2.completion.json`
  - **TC-005602** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005602.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005606** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device — TC-005606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005606.json` — 5 segments, 32 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005571** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005571.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005572** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005572.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005572.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005572.step2.completion.json`
  - **TC-005573** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005573.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005573.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005573.step2.completion.json`
  - **TC-005574** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005574.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005574.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005574.step2.completion.json`
  - **TC-005575** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005575.step1.auth-only.json` — 6 segments, 97 elements (35 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005575.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005575.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005575.step3.totals.json`
  - **TC-005576** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005576.step1.auth-only.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005576.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005576.step2.totals.json`
  - **TC-005577** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe — TC-005577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005577.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005577.step2.completion.json`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005587** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005587.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005588** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005588.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005588.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005588.step2.completion.json`
  - **TC-005589** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005589.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005589.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005589.step2.completion.json`
  - **TC-005590** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005590.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005590.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005590.step2.completion.json`
  - **TC-005591** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005591.step1.auth-only.json` — 6 segments, 97 elements (35 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005591.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005591.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005591.step3.totals.json`
  - **TC-005592** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005592.step1.auth-only.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005592.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005592.step2.totals.json`
  - **TC-005593** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005593.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005593.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005593.step2.completion.json`
  - **TC-005594** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005594.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005603** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005603.json` — 5 segments, 33 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3046` (spec_derived, pNone); `100.SegmentLength = 080` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005605** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed — TC-005605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005605.json` — 5 segments, 33 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005492** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005492.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005494** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005494.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005495** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005495.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005496** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005496.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005498** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005498.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005499** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005499.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005504** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005504.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005505** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005505.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005506** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005506.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005509** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005509.json` — 5 segments, 44 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005510** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005510.step1.purchase.json` — 5 segments, 79 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005510.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005510.step2.split-tender.json`
  - **TC-005511** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005511.step1.purchase.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005511.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005511.step2.totals.json`
  - **TC-005514** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005514.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005515** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005515.json` — 5 segments, 43 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005517** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005517.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005604** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-005604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005604.json` — 5 segments, 32 elements (11 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005545** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005545.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005547** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005547.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005548** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005548.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005549** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005549.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005551** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005551.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005552** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005552.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005557** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005557.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005558** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005558.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005559** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005559.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005562** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005562.json` — 5 segments, 44 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005563** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005563.step1.purchase.json` — 5 segments, 79 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005563.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005563.step2.split-tender.json`
  - **TC-005564** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005564.step1.purchase.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005564.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005564.step2.totals.json`
  - **TC-005567** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005567.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005568** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005568.json` — 5 segments, 43 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005570** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005570.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005455** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005455.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005457** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005457.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005458** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005458.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005459** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005459.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005461** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005461.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005462** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005462.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005467** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005467.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005468** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005468.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005469** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005469.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005470** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005470.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005473** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005473.json` — 5 segments, 44 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005474** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005474.json` — 5 segments, 43 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005475** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005475.json` — 5 segments, 40 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005476** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005476.step1.purchase.json` — 5 segments, 79 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005476.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005476.step2.split-tender.json`
  - **TC-005477** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005477.step1.purchase.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005477.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005477.step2.totals.json`
  - **TC-005481** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005481.json` — 5 segments, 43 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005483** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005483.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005484** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005484.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005485** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005485.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005486** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005486.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005487** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005487.json` — 5 segments, 40 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 8046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005488** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005488.json` — 5 segments, 40 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005489** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005489.json` — 5 segments, 40 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005490** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005490.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005491** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe — TC-005491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005491.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A046` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005518** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005518.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005520** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005520.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005521** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005521.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005522** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005522.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005524** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005524.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005525** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005525.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005530** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005530.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005531** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005531.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005532** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005532.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005535** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005535.json` — 5 segments, 44 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005536** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005536.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005537** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005537.step1.purchase.json` — 5 segments, 79 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005537.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005537.step2.split-tender.json`
  - **TC-005538** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005538.step1.purchase.json` — 6 segments, 57 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005538.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005538.step2.totals.json`
  - **TC-005541** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005541.json` — 5 segments, 40 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005542** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005542.json` — 5 segments, 43 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005544** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed — TC-005544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005544.json` — 5 segments, 43 elements (17 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0046` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
