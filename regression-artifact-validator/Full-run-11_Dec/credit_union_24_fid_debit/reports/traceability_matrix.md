# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-3825053665` · Filter `full-atl105` · Selection `{"network": ["CREDIT_UNION_24_FID"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:06:13.722913+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:06:20.215852+00:00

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
| Total scenarios / test cases | 87 / 183 |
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
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020662 |  | PASS | test_data/TD-TC-020662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020663 |  | PASS | test_data/TD-TC-020663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020664 |  | PASS | test_data/TD-TC-020664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020665 |  | PASS | test_data/TD-TC-020665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020666 |  | PASS | step 1: test_data/TD-TC-020666.step1.auth-only.json; step 2: test_data/TD-TC-020666.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020667 |  | PASS | step 1: test_data/TD-TC-020667.step1.auth-only.json; step 2: test_data/TD-TC-020667.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020668 |  | PASS | step 1: test_data/TD-TC-020668.step1.auth-only.json; step 2: test_data/TD-TC-020668.step2.completion.json; step 3: test_data/TD-TC-020668.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020669 |  | PASS | step 1: test_data/TD-TC-020669.step1.auth-only.json; step 2: test_data/TD-TC-020669.step2.completion.json; step 3: test_data/TD-TC-020669.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020670 |  | PASS | step 1: test_data/TD-TC-020670.step1.auth-only.json; step 2: test_data/TD-TC-020670.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020671 |  | PASS | step 1: test_data/TD-TC-020671.step1.auth-only.json; step 2: test_data/TD-TC-020671.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020672 |  | PASS | step 1: test_data/TD-TC-020672.step1.auth-only.json; step 2: test_data/TD-TC-020672.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020673 |  | PASS | step 1: test_data/TD-TC-020673.step1.auth-only.json; step 2: test_data/TD-TC-020673.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020674 |  | PASS | step 1: test_data/TD-TC-020674.step1.auth-only.json; step 2: test_data/TD-TC-020674.step2.cancellation.json; step 3: test_data/TD-TC-020674.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020675 |  | PASS | step 1: test_data/TD-TC-020675.step1.auth-only.json; step 2: test_data/TD-TC-020675.step2.cancellation.json; step 3: test_data/TD-TC-020675.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020676 |  | PASS | step 1: test_data/TD-TC-020676.step1.auth-only.json; step 2: test_data/TD-TC-020676.step2.completion.json; step 3: test_data/TD-TC-020676.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020677 |  | PASS | step 1: test_data/TD-TC-020677.step1.auth-only.json; step 2: test_data/TD-TC-020677.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020678 |  | PASS | step 1: test_data/TD-TC-020678.step1.auth-only.json; step 2: test_data/TD-TC-020678.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020679 |  | PASS | test_data/TD-TC-020679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020680 |  | PASS | test_data/TD-TC-020680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020681 |  | PASS | test_data/TD-TC-020681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020682 |  | PASS | test_data/TD-TC-020682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020683 |  | PASS | test_data/TD-TC-020683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020684 |  | PASS | step 1: test_data/TD-TC-020684.step1.auth-only.json; step 2: test_data/TD-TC-020684.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020685 |  | PASS | step 1: test_data/TD-TC-020685.step1.auth-only.json; step 2: test_data/TD-TC-020685.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020686 |  | PASS | step 1: test_data/TD-TC-020686.step1.auth-only.json; step 2: test_data/TD-TC-020686.step2.completion.json; step 3: test_data/TD-TC-020686.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020687 |  | PASS | step 1: test_data/TD-TC-020687.step1.auth-only.json; step 2: test_data/TD-TC-020687.step2.completion.json; step 3: test_data/TD-TC-020687.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020688 |  | PASS | step 1: test_data/TD-TC-020688.step1.auth-only.json; step 2: test_data/TD-TC-020688.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020689 |  | PASS | step 1: test_data/TD-TC-020689.step1.auth-only.json; step 2: test_data/TD-TC-020689.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020690 |  | PASS | step 1: test_data/TD-TC-020690.step1.auth-only.json; step 2: test_data/TD-TC-020690.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020691 |  | PASS | step 1: test_data/TD-TC-020691.step1.auth-only.json; step 2: test_data/TD-TC-020691.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020692 |  | PASS | step 1: test_data/TD-TC-020692.step1.auth-only.json; step 2: test_data/TD-TC-020692.step2.cancellation.json; step 3: test_data/TD-TC-020692.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020693 |  | PASS | step 1: test_data/TD-TC-020693.step1.auth-only.json; step 2: test_data/TD-TC-020693.step2.cancellation.json; step 3: test_data/TD-TC-020693.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020694 |  | PASS | step 1: test_data/TD-TC-020694.step1.auth-only.json; step 2: test_data/TD-TC-020694.step2.completion.json; step 3: test_data/TD-TC-020694.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020695 |  | PASS | step 1: test_data/TD-TC-020695.step1.auth-only.json; step 2: test_data/TD-TC-020695.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020696 |  | PASS | step 1: test_data/TD-TC-020696.step1.auth-only.json; step 2: test_data/TD-TC-020696.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020697 |  | PASS | test_data/TD-TC-020697.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-020734 |  | PASS | test_data/TD-TC-020734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020644 |  | PASS | test_data/TD-TC-020644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020645 |  | PASS | test_data/TD-TC-020645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020646 |  | PASS | test_data/TD-TC-020646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020647 |  | PASS | test_data/TD-TC-020647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020648 |  | PASS | step 1: test_data/TD-TC-020648.step1.auth-only.json; step 2: test_data/TD-TC-020648.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020649 |  | PASS | step 1: test_data/TD-TC-020649.step1.auth-only.json; step 2: test_data/TD-TC-020649.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020650 |  | PASS | step 1: test_data/TD-TC-020650.step1.auth-only.json; step 2: test_data/TD-TC-020650.step2.completion.json; step 3: test_data/TD-TC-020650.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020651 |  | PASS | step 1: test_data/TD-TC-020651.step1.auth-only.json; step 2: test_data/TD-TC-020651.step2.completion.json; step 3: test_data/TD-TC-020651.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020652 |  | PASS | step 1: test_data/TD-TC-020652.step1.auth-only.json; step 2: test_data/TD-TC-020652.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020653 |  | PASS | step 1: test_data/TD-TC-020653.step1.auth-only.json; step 2: test_data/TD-TC-020653.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020654 |  | PASS | step 1: test_data/TD-TC-020654.step1.auth-only.json; step 2: test_data/TD-TC-020654.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020655 |  | PASS | step 1: test_data/TD-TC-020655.step1.auth-only.json; step 2: test_data/TD-TC-020655.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020656 |  | PASS | step 1: test_data/TD-TC-020656.step1.auth-only.json; step 2: test_data/TD-TC-020656.step2.cancellation.json; step 3: test_data/TD-TC-020656.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020657 |  | PASS | step 1: test_data/TD-TC-020657.step1.auth-only.json; step 2: test_data/TD-TC-020657.step2.cancellation.json; step 3: test_data/TD-TC-020657.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020658 |  | PASS | step 1: test_data/TD-TC-020658.step1.auth-only.json; step 2: test_data/TD-TC-020658.step2.completion.json; step 3: test_data/TD-TC-020658.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020659 |  | PASS | step 1: test_data/TD-TC-020659.step1.auth-only.json; step 2: test_data/TD-TC-020659.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020660 |  | PASS | step 1: test_data/TD-TC-020660.step1.auth-only.json; step 2: test_data/TD-TC-020660.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020736 |  | PASS | test_data/TD-TC-020736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-020737 |  | PASS | test_data/TD-TC-020737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020724 |  | PASS | test_data/TD-TC-020724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020725 |  | PASS | test_data/TD-TC-020725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020726 |  | PASS | test_data/TD-TC-020726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020727 |  | PASS | step 1: test_data/TD-TC-020727.step1.balance-inquiry.json; step 2: test_data/TD-TC-020727.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020728 |  | PASS | test_data/TD-TC-020728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020729 |  | PASS | test_data/TD-TC-020729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020730 |  | PASS | test_data/TD-TC-020730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020731 |  | PASS | test_data/TD-TC-020731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020732 |  | PASS | step 1: test_data/TD-TC-020732.step1.balance-inquiry.json; step 2: test_data/TD-TC-020732.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020733 |  | PASS | test_data/TD-TC-020733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020719 |  | PASS | test_data/TD-TC-020719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020720 |  | PASS | test_data/TD-TC-020720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020721 |  | PASS | test_data/TD-TC-020721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020722 |  | PASS | step 1: test_data/TD-TC-020722.step1.balance-inquiry.json; step 2: test_data/TD-TC-020722.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020565 |  | PASS | test_data/TD-TC-020565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020566 |  | PASS | test_data/TD-TC-020566.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020567 |  | PASS | test_data/TD-TC-020567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020569 |  | PASS | test_data/TD-TC-020569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020570 |  | PASS | test_data/TD-TC-020570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020571 |  | PASS | test_data/TD-TC-020571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020572 |  | PASS | test_data/TD-TC-020572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020573 |  | PASS | test_data/TD-TC-020573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020575 |  | PASS | test_data/TD-TC-020575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020576 |  | PASS | test_data/TD-TC-020576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020583 |  | PASS | test_data/TD-TC-020583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020584 |  | PASS | test_data/TD-TC-020584.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020585 |  | PASS | test_data/TD-TC-020585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020586 |  | PASS | test_data/TD-TC-020586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020587 |  | PASS | step 1: test_data/TD-TC-020587.step1.purchase.json; step 2: test_data/TD-TC-020587.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020588 |  | PASS | step 1: test_data/TD-TC-020588.step1.purchase.json; step 2: test_data/TD-TC-020588.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020589 |  | PASS | step 1: test_data/TD-TC-020589.step1.purchase.json; step 2: test_data/TD-TC-020589.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020590 |  | PASS | step 1: test_data/TD-TC-020590.step1.purchase.json; step 2: test_data/TD-TC-020590.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020591 |  | PASS | step 1: test_data/TD-TC-020591.step1.purchase.json; step 2: test_data/TD-TC-020591.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020592 |  | PASS | step 1: test_data/TD-TC-020592.step1.purchase.json; step 2: test_data/TD-TC-020592.step2.timeout-reversal.json; step 3: test_data/TD-TC-020592.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020593 |  | PASS | step 1: test_data/TD-TC-020593.step1.purchase.json; step 2: test_data/TD-TC-020593.step2.timeout-reversal.json; step 3: test_data/TD-TC-020593.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020594 |  | PASS | step 1: test_data/TD-TC-020594.step1.purchase.json; step 2: test_data/TD-TC-020594.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020595 |  | PASS | step 1: test_data/TD-TC-020595.step1.purchase.json; step 2: test_data/TD-TC-020595.step2.timeout-reversal.json; step 3: test_data/TD-TC-020595.step3.timeout-reversal.json; step 4: test_data/TD-TC-020595.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020596 |  | PASS | step 1: test_data/TD-TC-020596.step1.purchase.json; step 2: test_data/TD-TC-020596.step2.reversal.json; step 3: test_data/TD-TC-020596.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020597 |  | PASS | step 1: test_data/TD-TC-020597.step1.purchase.json; step 2: test_data/TD-TC-020597.step2.timeout-reversal.json; step 3: test_data/TD-TC-020597.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020598 |  | PASS | step 1: test_data/TD-TC-020598.step1.purchase.json; step 2: test_data/TD-TC-020598.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020600 |  | PASS | test_data/TD-TC-020600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020601 |  | PASS | test_data/TD-TC-020601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020603 |  | PASS | test_data/TD-TC-020603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020604 |  | PASS | test_data/TD-TC-020604.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020605 |  | PASS | test_data/TD-TC-020605.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020606 |  | PASS | test_data/TD-TC-020606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020608 |  | PASS | test_data/TD-TC-020608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020609 |  | PASS | test_data/TD-TC-020609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020610 |  | PASS | test_data/TD-TC-020610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020611 |  | PASS | test_data/TD-TC-020611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020612 |  | PASS | test_data/TD-TC-020612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020614 |  | PASS | test_data/TD-TC-020614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020615 |  | PASS | test_data/TD-TC-020615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020622 |  | PASS | test_data/TD-TC-020622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020623 |  | PASS | test_data/TD-TC-020623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020624 |  | PASS | test_data/TD-TC-020624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020625 |  | PASS | test_data/TD-TC-020625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020626 |  | PASS | test_data/TD-TC-020626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020627 |  | PASS | step 1: test_data/TD-TC-020627.step1.purchase.json; step 2: test_data/TD-TC-020627.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020628 |  | PASS | step 1: test_data/TD-TC-020628.step1.purchase.json; step 2: test_data/TD-TC-020628.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020629 |  | PASS | step 1: test_data/TD-TC-020629.step1.purchase.json; step 2: test_data/TD-TC-020629.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020630 |  | PASS | step 1: test_data/TD-TC-020630.step1.purchase.json; step 2: test_data/TD-TC-020630.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020631 |  | PASS | step 1: test_data/TD-TC-020631.step1.purchase.json; step 2: test_data/TD-TC-020631.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020632 |  | PASS | step 1: test_data/TD-TC-020632.step1.purchase.json; step 2: test_data/TD-TC-020632.step2.timeout-reversal.json; step 3: test_data/TD-TC-020632.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020633 |  | PASS | step 1: test_data/TD-TC-020633.step1.purchase.json; step 2: test_data/TD-TC-020633.step2.timeout-reversal.json; step 3: test_data/TD-TC-020633.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020634 |  | PASS | step 1: test_data/TD-TC-020634.step1.purchase.json; step 2: test_data/TD-TC-020634.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020635 |  | PASS | step 1: test_data/TD-TC-020635.step1.purchase.json; step 2: test_data/TD-TC-020635.step2.timeout-reversal.json; step 3: test_data/TD-TC-020635.step3.timeout-reversal.json; step 4: test_data/TD-TC-020635.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020636 |  | PASS | step 1: test_data/TD-TC-020636.step1.purchase.json; step 2: test_data/TD-TC-020636.step2.reversal.json; step 3: test_data/TD-TC-020636.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020637 |  | PASS | step 1: test_data/TD-TC-020637.step1.purchase.json; step 2: test_data/TD-TC-020637.step2.timeout-reversal.json; step 3: test_data/TD-TC-020637.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020638 |  | PASS | step 1: test_data/TD-TC-020638.step1.purchase.json; step 2: test_data/TD-TC-020638.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020640 |  | PASS | test_data/TD-TC-020640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020641 |  | PASS | test_data/TD-TC-020641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020643 |  | PASS | test_data/TD-TC-020643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020520 |  | PASS | test_data/TD-TC-020520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020521 |  | PASS | test_data/TD-TC-020521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020522 |  | PASS | test_data/TD-TC-020522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020524 |  | PASS | test_data/TD-TC-020524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020525 |  | PASS | test_data/TD-TC-020525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020526 |  | PASS | test_data/TD-TC-020526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020527 |  | PASS | test_data/TD-TC-020527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020528 |  | PASS | test_data/TD-TC-020528.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020530 |  | PASS | test_data/TD-TC-020530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020531 |  | PASS | test_data/TD-TC-020531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020538 |  | PASS | test_data/TD-TC-020538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020539 |  | PASS | test_data/TD-TC-020539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020540 |  | PASS | test_data/TD-TC-020540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020541 |  | PASS | test_data/TD-TC-020541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020542 |  | PASS | test_data/TD-TC-020542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020543 |  | PASS | test_data/TD-TC-020543.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020544 |  | PASS | test_data/TD-TC-020544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020545 |  | PASS | step 1: test_data/TD-TC-020545.step1.purchase.json; step 2: test_data/TD-TC-020545.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020546 |  | PASS | step 1: test_data/TD-TC-020546.step1.purchase.json; step 2: test_data/TD-TC-020546.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020547 |  | PASS | step 1: test_data/TD-TC-020547.step1.purchase.json; step 2: test_data/TD-TC-020547.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020548 |  | PASS | step 1: test_data/TD-TC-020548.step1.purchase.json; step 2: test_data/TD-TC-020548.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020549 |  | PASS | step 1: test_data/TD-TC-020549.step1.purchase.json; step 2: test_data/TD-TC-020549.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020550 |  | PASS | step 1: test_data/TD-TC-020550.step1.purchase.json; step 2: test_data/TD-TC-020550.step2.timeout-reversal.json; step 3: test_data/TD-TC-020550.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020551 |  | PASS | step 1: test_data/TD-TC-020551.step1.purchase.json; step 2: test_data/TD-TC-020551.step2.timeout-reversal.json; step 3: test_data/TD-TC-020551.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020552 |  | PASS | step 1: test_data/TD-TC-020552.step1.purchase.json; step 2: test_data/TD-TC-020552.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020553 |  | PASS | step 1: test_data/TD-TC-020553.step1.purchase.json; step 2: test_data/TD-TC-020553.step2.timeout-reversal.json; step 3: test_data/TD-TC-020553.step3.timeout-reversal.json; step 4: test_data/TD-TC-020553.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020554 |  | PASS | step 1: test_data/TD-TC-020554.step1.purchase.json; step 2: test_data/TD-TC-020554.step2.reversal.json; step 3: test_data/TD-TC-020554.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020555 |  | PASS | step 1: test_data/TD-TC-020555.step1.purchase.json; step 2: test_data/TD-TC-020555.step2.timeout-reversal.json; step 3: test_data/TD-TC-020555.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020556 |  | PASS | step 1: test_data/TD-TC-020556.step1.purchase.json; step 2: test_data/TD-TC-020556.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020559 |  | PASS | test_data/TD-TC-020559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020561 |  | PASS | test_data/TD-TC-020561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020562 |  | PASS | test_data/TD-TC-020562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020563 |  | PASS | test_data/TD-TC-020563.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020564 |  | PASS | test_data/TD-TC-020564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020705 |  | PASS | test_data/TD-TC-020705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020706 |  | PASS | test_data/TD-TC-020706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020707 |  | PASS | test_data/TD-TC-020707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020708 |  | PASS | step 1: test_data/TD-TC-020708.step1.return.json; step 2: test_data/TD-TC-020708.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020709 |  | PASS | step 1: test_data/TD-TC-020709.step1.return.json; step 2: test_data/TD-TC-020709.step2.void-return.json; step 3: test_data/TD-TC-020709.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020710 |  | PASS | step 1: test_data/TD-TC-020710.step1.return.json; step 2: test_data/TD-TC-020710.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020711 |  | PASS | test_data/TD-TC-020711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020712 |  | PASS | test_data/TD-TC-020712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020713 |  | PASS | test_data/TD-TC-020713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020714 |  | PASS | test_data/TD-TC-020714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020715 |  | PASS | step 1: test_data/TD-TC-020715.step1.return.json; step 2: test_data/TD-TC-020715.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020716 |  | PASS | step 1: test_data/TD-TC-020716.step1.return.json; step 2: test_data/TD-TC-020716.step2.void-return.json; step 3: test_data/TD-TC-020716.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020717 |  | PASS | step 1: test_data/TD-TC-020717.step1.return.json; step 2: test_data/TD-TC-020717.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020718 |  | PASS | test_data/TD-TC-020718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020698 |  | PASS | test_data/TD-TC-020698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020699 |  | PASS | test_data/TD-TC-020699.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020700 |  | PASS | test_data/TD-TC-020700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020701 |  | PASS | step 1: test_data/TD-TC-020701.step1.return.json; step 2: test_data/TD-TC-020701.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020702 |  | PASS | step 1: test_data/TD-TC-020702.step1.return.json; step 2: test_data/TD-TC-020702.step2.void-return.json; step 3: test_data/TD-TC-020702.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-020703 |  | PASS | step 1: test_data/TD-TC-020703.step1.return.json; step 2: test_data/TD-TC-020703.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-73DD4DB8 | BUYPASS ATL105 Credit Union 24-FID Debit | TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-73DD4DB8 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Credit Union 24-FID Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020662** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020662.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020663** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020663.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020664** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020664.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020665** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020665.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020666** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020666.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020666.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020666.step2.cancellation.json`
  - **TC-020667** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020667.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020667.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020667.step2.completion.json`
  - **TC-020668** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020668.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020668.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020668.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-020668.step3.reversal.json`
  - **TC-020669** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020669.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020669.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020669.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020669.step3.timeout-reversal.json`
  - **TC-020670** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020670.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020670.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020670.step2.completion.json`
  - **TC-020671** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020671.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020671.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020671.step2.completion.json`
  - **TC-020672** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020672.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020672.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020672.step2.cancellation.json`
  - **TC-020673** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020673.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020673.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-020673.step2.split-tender.json`
  - **TC-020674** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020674.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020674.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020674.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-020674.step3.cancellation.json`
  - **TC-020675** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020675.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020675.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020675.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020675.step3.totals.json`
  - **TC-020676** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020676.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020676.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020676.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020676.step3.totals.json`
  - **TC-020677** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020677.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020677.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020677.step2.totals.json`
  - **TC-020678** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020678.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020678.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020678.step2.completion.json`
  - **TC-020679** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe — TC-020679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020679.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020680** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020680.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020681** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020681.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020682** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020682.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020683** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020683.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020684** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020684.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020684.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020684.step2.cancellation.json`
  - **TC-020685** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020685.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020685.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020685.step2.completion.json`
  - **TC-020686** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020686.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020686.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020686.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-020686.step3.reversal.json`
  - **TC-020687** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020687.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020687.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020687.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020687.step3.timeout-reversal.json`
  - **TC-020688** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020688.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020688.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020688.step2.completion.json`
  - **TC-020689** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020689.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020689.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020689.step2.completion.json`
  - **TC-020690** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020690.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020690.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020690.step2.cancellation.json`
  - **TC-020691** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020691.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020691.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-020691.step2.split-tender.json`
  - **TC-020692** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020692.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020692.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020692.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-020692.step3.cancellation.json`
  - **TC-020693** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020693.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020693.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020693.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020693.step3.totals.json`
  - **TC-020694** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020694.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020694.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020694.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020694.step3.totals.json`
  - **TC-020695** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020695.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020695.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020695.step2.totals.json`
  - **TC-020696** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020696.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020696.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020696.step2.completion.json`
  - **TC-020697** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020697.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020734** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device — TC-020734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020734.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020644** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020644.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020645** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020645.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020646** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020646.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020647** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020647.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020648** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020648.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020648.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020648.step2.cancellation.json`
  - **TC-020649** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020649.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020649.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020649.step2.completion.json`
  - **TC-020650** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020650.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020650.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020650.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-020650.step3.reversal.json`
  - **TC-020651** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020651.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020651.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020651.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020651.step3.timeout-reversal.json`
  - **TC-020652** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020652.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020652.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020652.step2.completion.json`
  - **TC-020653** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020653.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020653.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020653.step2.completion.json`
  - **TC-020654** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020654.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020654.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020654.step2.cancellation.json`
  - **TC-020655** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020655.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020655.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-020655.step2.split-tender.json`
  - **TC-020656** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020656.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020656.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020656.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-020656.step3.cancellation.json`
  - **TC-020657** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020657.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020657.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-020657.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020657.step3.totals.json`
  - **TC-020658** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020658.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020658.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020658.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020658.step3.totals.json`
  - **TC-020659** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020659.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020659.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020659.step2.totals.json`
  - **TC-020660** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020660.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-020660.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-020660.step2.completion.json`
  - **TC-020736** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020736.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-020737** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe — TC-020737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020737.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020724** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe — TC-020724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020724.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020725** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe — TC-020725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020725.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020726** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe — TC-020726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020726.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020727** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe — TC-020727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020727.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020727.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020727.step2.totals.json`
  - **TC-020728** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe — TC-020728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020728.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020729** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-020729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020729.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020730** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-020730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020730.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020731** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-020731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020731.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020732** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-020732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020732.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020732.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020732.step2.totals.json`
  - **TC-020733** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-020733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020733.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020719** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe — TC-020719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020719.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020720** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe — TC-020720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020720.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020721** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe — TC-020721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020721.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020722** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe — TC-020722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020722.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020722.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020722.step2.totals.json`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020565** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020565.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020566** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020566.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020567** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020567.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020569** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020569.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020570** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020570.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020571** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020571.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020572** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020572.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020573** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020573.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020575** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020575.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020576** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020576.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020583** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020583.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020584** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020584.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020585** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020585.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020586** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020586.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020587** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020587.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020587.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020587.step2.reversal.json`
  - **TC-020588** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020588.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020588.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020588.step2.timeout-reversal.json`
  - **TC-020589** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020589.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020589.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020589.step2.void.json`
  - **TC-020590** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020590.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020590.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020590.step2.timeout-reversal.json`
  - **TC-020591** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020591.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020591.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020591.step2.split-tender.json`
  - **TC-020592** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020592.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020592.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020592.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020592.step3.timeout-reversal.json`
  - **TC-020593** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020593.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020593.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020593.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020593.step3.purchase.json`
  - **TC-020594** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020594.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020594.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020594.step2.timeout-reversal.json`
  - **TC-020595** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020595.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020595.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020595.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020595.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020595.step4.timeout-reversal.json`
  - **TC-020596** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020596.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020596.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020596.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020596.step3.totals.json`
  - **TC-020597** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020597.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020597.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020597.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020597.step3.totals.json`
  - **TC-020598** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020598.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020598.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020598.step2.totals.json`
  - **TC-020600** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020600.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020601** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020601.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020603** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe — TC-020603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020603.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020604** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020604.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020605** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020605.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020606** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020606.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020608** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020608.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020609** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020609.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020610** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020610.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020611** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020611.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020612** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020612.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020614** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020614.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020615** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020615.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020622** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020622.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020623** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020623.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020624** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020624.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020625** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020625.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020626** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020626.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020627** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020627.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020627.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020627.step2.reversal.json`
  - **TC-020628** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020628.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020628.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020628.step2.timeout-reversal.json`
  - **TC-020629** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020629.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020629.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020629.step2.void.json`
  - **TC-020630** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020630.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020630.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020630.step2.timeout-reversal.json`
  - **TC-020631** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020631.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020631.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020631.step2.split-tender.json`
  - **TC-020632** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020632.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020632.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020632.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020632.step3.timeout-reversal.json`
  - **TC-020633** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020633.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020633.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020633.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020633.step3.purchase.json`
  - **TC-020634** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020634.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020634.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020634.step2.timeout-reversal.json`
  - **TC-020635** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020635.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020635.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020635.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020635.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020635.step4.timeout-reversal.json`
  - **TC-020636** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020636.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020636.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020636.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020636.step3.totals.json`
  - **TC-020637** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020637.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020637.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020637.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020637.step3.totals.json`
  - **TC-020638** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020638.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020638.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020638.step2.totals.json`
  - **TC-020640** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020640.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020641** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020641.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020643** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-020643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020643.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020520** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020520.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020521** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020521.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020522** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020522.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020524** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020524.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020525** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020525.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020526** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020526.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020527** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020527.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020528** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020528.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020530** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020530.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020531** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020531.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020538** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020538.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020539** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020539.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020540** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020540.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020541** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020541.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020542** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020542.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020543** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020543.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020544** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020544.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020545** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020545.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020545.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020545.step2.reversal.json`
  - **TC-020546** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020546.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020546.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020546.step2.timeout-reversal.json`
  - **TC-020547** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020547.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020547.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020547.step2.void.json`
  - **TC-020548** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020548.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020548.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020548.step2.timeout-reversal.json`
  - **TC-020549** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020549.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020549.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020549.step2.split-tender.json`
  - **TC-020550** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020550.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020550.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020550.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020550.step3.timeout-reversal.json`
  - **TC-020551** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020551.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020551.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020551.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020551.step3.purchase.json`
  - **TC-020552** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020552.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020552.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020552.step2.timeout-reversal.json`
  - **TC-020553** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020553.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020553.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020553.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020553.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020553.step4.timeout-reversal.json`
  - **TC-020554** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020554.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020554.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020554.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020554.step3.totals.json`
  - **TC-020555** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020555.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020555.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020555.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020555.step3.totals.json`
  - **TC-020556** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020556.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020556.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020556.step2.totals.json`
  - **TC-020559** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020559.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020561** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020561.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020562** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020562.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020563** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020563.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020564** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe — TC-020564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020564.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020705** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020705.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020706** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020706.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020707** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020707.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020708** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020708.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020708.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020708.step2.void-return.json`
  - **TC-020709** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020709.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020709.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020709.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020709.step3.totals.json`
  - **TC-020710** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020710.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020710.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020710.step2.totals.json`
  - **TC-020711** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe — TC-020711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020711.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020712** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020712.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020713** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020713.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020714** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020714.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020715** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020715.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020715.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020715.step2.void-return.json`
  - **TC-020716** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020716.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020716.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020716.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020716.step3.totals.json`
  - **TC-020717** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020717.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020717.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020717.step2.totals.json`
  - **TC-020718** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device — TC-020718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020718.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020698** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe — TC-020698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020698.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020699** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe — TC-020699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020699.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020700** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe — TC-020700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020700.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020701** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe — TC-020701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020701.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020701.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020701.step2.void-return.json`
  - **TC-020702** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe — TC-020702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020702.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020702.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020702.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020702.step3.totals.json`
  - **TC-020703** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe — TC-020703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020703.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020703.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020703.step2.totals.json`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
