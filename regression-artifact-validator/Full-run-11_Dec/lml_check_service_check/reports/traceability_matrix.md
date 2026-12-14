# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-36d24a71f6` · Filter `full-atl105` · Selection `{"network": ["LML_CHECK_SERVICE"], "platform": ["BUYPASS"], "program": ["CHECK"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:34:32.088532+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:34:33.392492+00:00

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
| Total scenarios / test cases | 60 / 105 |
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
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024575 |  | PASS | test_data/TD-TC-024575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024576 |  | PASS | step 1: test_data/TD-TC-024576.step1.auth-only.json; step 2: test_data/TD-TC-024576.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024577 |  | PASS | step 1: test_data/TD-TC-024577.step1.auth-only.json; step 2: test_data/TD-TC-024577.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024578 |  | PASS | step 1: test_data/TD-TC-024578.step1.auth-only.json; step 2: test_data/TD-TC-024578.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024579 |  | PASS | step 1: test_data/TD-TC-024579.step1.auth-only.json; step 2: test_data/TD-TC-024579.step2.completion.json; step 3: test_data/TD-TC-024579.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024580 |  | PASS | step 1: test_data/TD-TC-024580.step1.auth-only.json; step 2: test_data/TD-TC-024580.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024581 |  | PASS | step 1: test_data/TD-TC-024581.step1.auth-only.json; step 2: test_data/TD-TC-024581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024582 |  | PASS | test_data/TD-TC-024582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024591 |  | PASS | test_data/TD-TC-024591.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024592 |  | PASS | step 1: test_data/TD-TC-024592.step1.auth-only.json; step 2: test_data/TD-TC-024592.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024593 |  | PASS | step 1: test_data/TD-TC-024593.step1.auth-only.json; step 2: test_data/TD-TC-024593.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024594 |  | PASS | step 1: test_data/TD-TC-024594.step1.auth-only.json; step 2: test_data/TD-TC-024594.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024595 |  | PASS | step 1: test_data/TD-TC-024595.step1.auth-only.json; step 2: test_data/TD-TC-024595.step2.completion.json; step 3: test_data/TD-TC-024595.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024596 |  | PASS | step 1: test_data/TD-TC-024596.step1.auth-only.json; step 2: test_data/TD-TC-024596.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024597 |  | PASS | step 1: test_data/TD-TC-024597.step1.auth-only.json; step 2: test_data/TD-TC-024597.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024598 |  | PASS | test_data/TD-TC-024598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024567 |  | PASS | test_data/TD-TC-024567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024568 |  | PASS | step 1: test_data/TD-TC-024568.step1.auth-only.json; step 2: test_data/TD-TC-024568.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024569 |  | PASS | step 1: test_data/TD-TC-024569.step1.auth-only.json; step 2: test_data/TD-TC-024569.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024570 |  | PASS | step 1: test_data/TD-TC-024570.step1.auth-only.json; step 2: test_data/TD-TC-024570.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024571 |  | PASS | step 1: test_data/TD-TC-024571.step1.auth-only.json; step 2: test_data/TD-TC-024571.step2.completion.json; step 3: test_data/TD-TC-024571.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024572 |  | PASS | step 1: test_data/TD-TC-024572.step1.auth-only.json; step 2: test_data/TD-TC-024572.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024573 |  | PASS | step 1: test_data/TD-TC-024573.step1.auth-only.json; step 2: test_data/TD-TC-024573.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024583 |  | PASS | test_data/TD-TC-024583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024584 |  | PASS | step 1: test_data/TD-TC-024584.step1.auth-only.json; step 2: test_data/TD-TC-024584.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024585 |  | PASS | step 1: test_data/TD-TC-024585.step1.auth-only.json; step 2: test_data/TD-TC-024585.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024586 |  | PASS | step 1: test_data/TD-TC-024586.step1.auth-only.json; step 2: test_data/TD-TC-024586.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024587 |  | PASS | step 1: test_data/TD-TC-024587.step1.auth-only.json; step 2: test_data/TD-TC-024587.step2.completion.json; step 3: test_data/TD-TC-024587.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024588 |  | PASS | step 1: test_data/TD-TC-024588.step1.auth-only.json; step 2: test_data/TD-TC-024588.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024589 |  | PASS | step 1: test_data/TD-TC-024589.step1.auth-only.json; step 2: test_data/TD-TC-024589.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024590 |  | PASS | test_data/TD-TC-024590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL | business_scenario | request | TC-024599 |  | PASS | test_data/TD-TC-024599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-024600 |  | PASS | test_data/TD-TC-024600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024493 |  | PASS | test_data/TD-TC-024493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024495 |  | PASS | test_data/TD-TC-024495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024496 |  | PASS | test_data/TD-TC-024496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024497 |  | PASS | test_data/TD-TC-024497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024499 |  | PASS | test_data/TD-TC-024499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024500 |  | PASS | test_data/TD-TC-024500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024505 |  | PASS | test_data/TD-TC-024505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024506 |  | PASS | test_data/TD-TC-024506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024507 |  | PASS | test_data/TD-TC-024507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024508 |  | PASS | test_data/TD-TC-024508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024509 |  | PASS | step 1: test_data/TD-TC-024509.step1.purchase.json; step 2: test_data/TD-TC-024509.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024510 |  | PASS | step 1: test_data/TD-TC-024510.step1.purchase.json; step 2: test_data/TD-TC-024510.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024513 |  | PASS | test_data/TD-TC-024513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024514 |  | PASS | test_data/TD-TC-024514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024516 |  | PASS | test_data/TD-TC-024516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024542 |  | PASS | test_data/TD-TC-024542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024544 |  | PASS | test_data/TD-TC-024544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024545 |  | PASS | test_data/TD-TC-024545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024546 |  | PASS | test_data/TD-TC-024546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024548 |  | PASS | test_data/TD-TC-024548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024549 |  | PASS | test_data/TD-TC-024549.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024554 |  | PASS | test_data/TD-TC-024554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024555 |  | PASS | test_data/TD-TC-024555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024556 |  | PASS | test_data/TD-TC-024556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024557 |  | PASS | test_data/TD-TC-024557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024558 |  | PASS | test_data/TD-TC-024558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024559 |  | PASS | step 1: test_data/TD-TC-024559.step1.purchase.json; step 2: test_data/TD-TC-024559.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024560 |  | PASS | step 1: test_data/TD-TC-024560.step1.purchase.json; step 2: test_data/TD-TC-024560.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024563 |  | PASS | test_data/TD-TC-024563.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024564 |  | PASS | test_data/TD-TC-024564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024566 |  | PASS | test_data/TD-TC-024566.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024458 |  | PASS | test_data/TD-TC-024458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024460 |  | PASS | test_data/TD-TC-024460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024461 |  | PASS | test_data/TD-TC-024461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024462 |  | PASS | test_data/TD-TC-024462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024464 |  | PASS | test_data/TD-TC-024464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024465 |  | PASS | test_data/TD-TC-024465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024470 |  | PASS | test_data/TD-TC-024470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024471 |  | PASS | test_data/TD-TC-024471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024472 |  | PASS | test_data/TD-TC-024472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024473 |  | PASS | test_data/TD-TC-024473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024474 |  | PASS | test_data/TD-TC-024474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024475 |  | PASS | test_data/TD-TC-024475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024476 |  | PASS | test_data/TD-TC-024476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024477 |  | PASS | step 1: test_data/TD-TC-024477.step1.purchase.json; step 2: test_data/TD-TC-024477.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024478 |  | PASS | step 1: test_data/TD-TC-024478.step1.purchase.json; step 2: test_data/TD-TC-024478.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024482 |  | PASS | test_data/TD-TC-024482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024484 |  | PASS | test_data/TD-TC-024484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024485 |  | PASS | test_data/TD-TC-024485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024486 |  | PASS | test_data/TD-TC-024486.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024487 |  | PASS | test_data/TD-TC-024487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024488 |  | PASS | test_data/TD-TC-024488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024489 |  | PASS | test_data/TD-TC-024489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024490 |  | PASS | test_data/TD-TC-024490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024491 |  | PASS | test_data/TD-TC-024491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024492 |  | PASS | test_data/TD-TC-024492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024517 |  | PASS | test_data/TD-TC-024517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024519 |  | PASS | test_data/TD-TC-024519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024520 |  | PASS | test_data/TD-TC-024520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024521 |  | PASS | test_data/TD-TC-024521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024523 |  | PASS | test_data/TD-TC-024523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024524 |  | PASS | test_data/TD-TC-024524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024529 |  | PASS | test_data/TD-TC-024529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024530 |  | PASS | test_data/TD-TC-024530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024531 |  | PASS | test_data/TD-TC-024531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024532 |  | PASS | test_data/TD-TC-024532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024533 |  | PASS | test_data/TD-TC-024533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024534 |  | PASS | step 1: test_data/TD-TC-024534.step1.purchase.json; step 2: test_data/TD-TC-024534.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024535 |  | PASS | step 1: test_data/TD-TC-024535.step1.purchase.json; step 2: test_data/TD-TC-024535.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024538 |  | PASS | test_data/TD-TC-024538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024539 |  | PASS | test_data/TD-TC-024539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL | business_scenario | request | TC-024541 |  | PASS | test_data/TD-TC-024541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-804089D7 | BUYPASS ATL105 LML Check Service Check | TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-804089D7 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 LML Check Service Check
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024575** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024575.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024576** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024576.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024576.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024576.step2.completion.json`
  - **TC-024577** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024577.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024577.step2.completion.json`
  - **TC-024578** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024578.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024578.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024578.step2.completion.json`
  - **TC-024579** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024579.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024579.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024579.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024579.step3.totals.json`
  - **TC-024580** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024580.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024580.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024580.step2.totals.json`
  - **TC-024581** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024581.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024581.step2.completion.json`
  - **TC-024582** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe — TC-024582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024582.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024591** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024591.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024592** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024592.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024592.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024592.step2.completion.json`
  - **TC-024593** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024593.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024593.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024593.step2.completion.json`
  - **TC-024594** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024594.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024594.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024594.step2.completion.json`
  - **TC-024595** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024595.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024595.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024595.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024595.step3.totals.json`
  - **TC-024596** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024596.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024596.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024596.step2.totals.json`
  - **TC-024597** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024597.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024597.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024597.step2.completion.json`
  - **TC-024598** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device — TC-024598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024598.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024567** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024567.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024568** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024568.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024568.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024568.step2.completion.json`
  - **TC-024569** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024569.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024569.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024569.step2.completion.json`
  - **TC-024570** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024570.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024570.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024570.step2.completion.json`
  - **TC-024571** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024571.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024571.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024571.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024571.step3.totals.json`
  - **TC-024572** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024572.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024572.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024572.step2.totals.json`
  - **TC-024573** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe — TC-024573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024573.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024573.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024573.step2.completion.json`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024583** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024583.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024584** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024584.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024584.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024584.step2.completion.json`
  - **TC-024585** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024585.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024585.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024585.step2.completion.json`
  - **TC-024586** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024586.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024586.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024586.step2.completion.json`
  - **TC-024587** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024587.step1.auth-only.json` — 5 segments, 87 elements (31 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024587.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024587.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024587.step3.totals.json`
  - **TC-024588** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024588.step1.auth-only.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024588.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024588.step2.totals.json`
  - **TC-024589** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024589.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024589.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024589.step2.completion.json`
  - **TC-024590** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024590.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024599** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024599.json` — 4 segments, 28 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3045` (spec_derived, pNone); `100.SegmentLength = 080` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024600** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed — TC-024600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024600.json` — 5 segments, 37 elements (9 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024493** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024493.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024495** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024495.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024496** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024496.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024497** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024497.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024499** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024499.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024500** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024500.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024505** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024505.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024506** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024506.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024507** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024507.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024508** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024508.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024509** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024509.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024509.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024509.step2.split-tender.json`
  - **TC-024510** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024510.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024510.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024510.step2.totals.json`
  - **TC-024513** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024513.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024514** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024514.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024516** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe — TC-024516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024516.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024542** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024542.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024544** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024544.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024545** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024545.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024546** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024546.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024548** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024548.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024549** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024549.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024554** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024554.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024555** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024555.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024556** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024556.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024557** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024557.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024558** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024558.json` — 5 segments, 37 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024559** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024559.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024559.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024559.step2.split-tender.json`
  - **TC-024560** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024560.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024560.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024560.step2.totals.json`
  - **TC-024563** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024563.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024564** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024564.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024566** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device — TC-024566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024566.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024458** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024458.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024460** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024460.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024461** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024461.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024462** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024462.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024464** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024464.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024465** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024465.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024470** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024470.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024471** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024471.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024472** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024472.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024473** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024473.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024474** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024474.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024475** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024475.json` — 4 segments, 38 elements (14 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024476** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024476.json` — 4 segments, 35 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024477** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024477.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024477.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024477.step2.split-tender.json`
  - **TC-024478** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024478.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024478.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024478.step2.totals.json`
  - **TC-024482** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024482.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024484** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024484.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024485** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024485.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024486** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024486.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024487** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024487.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024488** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024488.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 8045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024489** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024489.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024490** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024490.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024491** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024491.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024492** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe — TC-024492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024492.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A045` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024517** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024517.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024519** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024519.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024520** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024520.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024521** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024521.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024523** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024523.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024524** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024524.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024529** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024529.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024530** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024530.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024531** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024531.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024532** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024532.json` — 4 segments, 39 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024533** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024533.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024534** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024534.step1.purchase.json` — 4 segments, 69 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024534.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024534.step2.split-tender.json`
  - **TC-024535** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024535.step1.purchase.json` — 5 segments, 52 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024535.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024535.step2.totals.json`
  - **TC-024538** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024538.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024539** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024539.json` — 4 segments, 38 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024541** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed — TC-024541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024541.json` — 4 segments, 38 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0045` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-LML_CHECK_SERVICE-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 LML Check Service Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
