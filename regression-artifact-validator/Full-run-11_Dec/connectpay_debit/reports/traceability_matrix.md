# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-c418c5455b` · Filter `full-atl105` · Selection `{"network": ["CONNECTPAY"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:13:00.812469+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:13:02.590029+00:00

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
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014847 |  | PASS | test_data/TD-TC-014847.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014848 |  | PASS | test_data/TD-TC-014848.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014849 |  | PASS | test_data/TD-TC-014849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014850 |  | PASS | test_data/TD-TC-014850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014851 |  | PASS | step 1: test_data/TD-TC-014851.step1.auth-only.json; step 2: test_data/TD-TC-014851.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014852 |  | PASS | step 1: test_data/TD-TC-014852.step1.auth-only.json; step 2: test_data/TD-TC-014852.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014853 |  | PASS | step 1: test_data/TD-TC-014853.step1.auth-only.json; step 2: test_data/TD-TC-014853.step2.completion.json; step 3: test_data/TD-TC-014853.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014854 |  | PASS | step 1: test_data/TD-TC-014854.step1.auth-only.json; step 2: test_data/TD-TC-014854.step2.completion.json; step 3: test_data/TD-TC-014854.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014855 |  | PASS | step 1: test_data/TD-TC-014855.step1.auth-only.json; step 2: test_data/TD-TC-014855.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014856 |  | PASS | step 1: test_data/TD-TC-014856.step1.auth-only.json; step 2: test_data/TD-TC-014856.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014857 |  | PASS | step 1: test_data/TD-TC-014857.step1.auth-only.json; step 2: test_data/TD-TC-014857.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014858 |  | PASS | step 1: test_data/TD-TC-014858.step1.auth-only.json; step 2: test_data/TD-TC-014858.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014859 |  | PASS | step 1: test_data/TD-TC-014859.step1.auth-only.json; step 2: test_data/TD-TC-014859.step2.cancellation.json; step 3: test_data/TD-TC-014859.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014860 |  | PASS | step 1: test_data/TD-TC-014860.step1.auth-only.json; step 2: test_data/TD-TC-014860.step2.cancellation.json; step 3: test_data/TD-TC-014860.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014861 |  | PASS | step 1: test_data/TD-TC-014861.step1.auth-only.json; step 2: test_data/TD-TC-014861.step2.completion.json; step 3: test_data/TD-TC-014861.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014862 |  | PASS | step 1: test_data/TD-TC-014862.step1.auth-only.json; step 2: test_data/TD-TC-014862.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014863 |  | PASS | step 1: test_data/TD-TC-014863.step1.auth-only.json; step 2: test_data/TD-TC-014863.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014864 |  | PASS | test_data/TD-TC-014864.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014865 |  | PASS | test_data/TD-TC-014865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014866 |  | PASS | test_data/TD-TC-014866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014867 |  | PASS | test_data/TD-TC-014867.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014868 |  | PASS | test_data/TD-TC-014868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014869 |  | PASS | step 1: test_data/TD-TC-014869.step1.auth-only.json; step 2: test_data/TD-TC-014869.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014870 |  | PASS | step 1: test_data/TD-TC-014870.step1.auth-only.json; step 2: test_data/TD-TC-014870.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014871 |  | PASS | step 1: test_data/TD-TC-014871.step1.auth-only.json; step 2: test_data/TD-TC-014871.step2.completion.json; step 3: test_data/TD-TC-014871.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014872 |  | PASS | step 1: test_data/TD-TC-014872.step1.auth-only.json; step 2: test_data/TD-TC-014872.step2.completion.json; step 3: test_data/TD-TC-014872.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014873 |  | PASS | step 1: test_data/TD-TC-014873.step1.auth-only.json; step 2: test_data/TD-TC-014873.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014874 |  | PASS | step 1: test_data/TD-TC-014874.step1.auth-only.json; step 2: test_data/TD-TC-014874.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014875 |  | PASS | step 1: test_data/TD-TC-014875.step1.auth-only.json; step 2: test_data/TD-TC-014875.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014876 |  | PASS | step 1: test_data/TD-TC-014876.step1.auth-only.json; step 2: test_data/TD-TC-014876.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014877 |  | PASS | step 1: test_data/TD-TC-014877.step1.auth-only.json; step 2: test_data/TD-TC-014877.step2.cancellation.json; step 3: test_data/TD-TC-014877.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014878 |  | PASS | step 1: test_data/TD-TC-014878.step1.auth-only.json; step 2: test_data/TD-TC-014878.step2.cancellation.json; step 3: test_data/TD-TC-014878.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014879 |  | PASS | step 1: test_data/TD-TC-014879.step1.auth-only.json; step 2: test_data/TD-TC-014879.step2.completion.json; step 3: test_data/TD-TC-014879.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014880 |  | PASS | step 1: test_data/TD-TC-014880.step1.auth-only.json; step 2: test_data/TD-TC-014880.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014881 |  | PASS | step 1: test_data/TD-TC-014881.step1.auth-only.json; step 2: test_data/TD-TC-014881.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014882 |  | PASS | test_data/TD-TC-014882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014919 |  | PASS | test_data/TD-TC-014919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014829 |  | PASS | test_data/TD-TC-014829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014830 |  | PASS | test_data/TD-TC-014830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014831 |  | PASS | test_data/TD-TC-014831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014832 |  | PASS | test_data/TD-TC-014832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014833 |  | PASS | step 1: test_data/TD-TC-014833.step1.auth-only.json; step 2: test_data/TD-TC-014833.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014834 |  | PASS | step 1: test_data/TD-TC-014834.step1.auth-only.json; step 2: test_data/TD-TC-014834.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014835 |  | PASS | step 1: test_data/TD-TC-014835.step1.auth-only.json; step 2: test_data/TD-TC-014835.step2.completion.json; step 3: test_data/TD-TC-014835.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014836 |  | PASS | step 1: test_data/TD-TC-014836.step1.auth-only.json; step 2: test_data/TD-TC-014836.step2.completion.json; step 3: test_data/TD-TC-014836.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014837 |  | PASS | step 1: test_data/TD-TC-014837.step1.auth-only.json; step 2: test_data/TD-TC-014837.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014838 |  | PASS | step 1: test_data/TD-TC-014838.step1.auth-only.json; step 2: test_data/TD-TC-014838.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014839 |  | PASS | step 1: test_data/TD-TC-014839.step1.auth-only.json; step 2: test_data/TD-TC-014839.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014840 |  | PASS | step 1: test_data/TD-TC-014840.step1.auth-only.json; step 2: test_data/TD-TC-014840.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014841 |  | PASS | step 1: test_data/TD-TC-014841.step1.auth-only.json; step 2: test_data/TD-TC-014841.step2.cancellation.json; step 3: test_data/TD-TC-014841.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014842 |  | PASS | step 1: test_data/TD-TC-014842.step1.auth-only.json; step 2: test_data/TD-TC-014842.step2.cancellation.json; step 3: test_data/TD-TC-014842.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014843 |  | PASS | step 1: test_data/TD-TC-014843.step1.auth-only.json; step 2: test_data/TD-TC-014843.step2.completion.json; step 3: test_data/TD-TC-014843.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014844 |  | PASS | step 1: test_data/TD-TC-014844.step1.auth-only.json; step 2: test_data/TD-TC-014844.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014845 |  | PASS | step 1: test_data/TD-TC-014845.step1.auth-only.json; step 2: test_data/TD-TC-014845.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014921 |  | PASS | test_data/TD-TC-014921.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014922 |  | PASS | test_data/TD-TC-014922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014909 |  | PASS | test_data/TD-TC-014909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014910 |  | PASS | test_data/TD-TC-014910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014911 |  | PASS | test_data/TD-TC-014911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014912 |  | PASS | step 1: test_data/TD-TC-014912.step1.balance-inquiry.json; step 2: test_data/TD-TC-014912.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014913 |  | PASS | test_data/TD-TC-014913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014914 |  | PASS | test_data/TD-TC-014914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014915 |  | PASS | test_data/TD-TC-014915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014916 |  | PASS | test_data/TD-TC-014916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014917 |  | PASS | step 1: test_data/TD-TC-014917.step1.balance-inquiry.json; step 2: test_data/TD-TC-014917.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014918 |  | PASS | test_data/TD-TC-014918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014904 |  | PASS | test_data/TD-TC-014904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014905 |  | PASS | test_data/TD-TC-014905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014906 |  | PASS | test_data/TD-TC-014906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014907 |  | PASS | step 1: test_data/TD-TC-014907.step1.balance-inquiry.json; step 2: test_data/TD-TC-014907.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014750 |  | PASS | test_data/TD-TC-014750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014751 |  | PASS | test_data/TD-TC-014751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014752 |  | PASS | test_data/TD-TC-014752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014754 |  | PASS | test_data/TD-TC-014754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014755 |  | PASS | test_data/TD-TC-014755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014756 |  | PASS | test_data/TD-TC-014756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014757 |  | PASS | test_data/TD-TC-014757.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014758 |  | PASS | test_data/TD-TC-014758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014760 |  | PASS | test_data/TD-TC-014760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014761 |  | PASS | test_data/TD-TC-014761.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014768 |  | PASS | test_data/TD-TC-014768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014769 |  | PASS | test_data/TD-TC-014769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014770 |  | PASS | test_data/TD-TC-014770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014771 |  | PASS | test_data/TD-TC-014771.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014772 |  | PASS | step 1: test_data/TD-TC-014772.step1.purchase.json; step 2: test_data/TD-TC-014772.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014773 |  | PASS | step 1: test_data/TD-TC-014773.step1.purchase.json; step 2: test_data/TD-TC-014773.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014774 |  | PASS | step 1: test_data/TD-TC-014774.step1.purchase.json; step 2: test_data/TD-TC-014774.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014775 |  | PASS | step 1: test_data/TD-TC-014775.step1.purchase.json; step 2: test_data/TD-TC-014775.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014776 |  | PASS | step 1: test_data/TD-TC-014776.step1.purchase.json; step 2: test_data/TD-TC-014776.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014777 |  | PASS | step 1: test_data/TD-TC-014777.step1.purchase.json; step 2: test_data/TD-TC-014777.step2.timeout-reversal.json; step 3: test_data/TD-TC-014777.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014778 |  | PASS | step 1: test_data/TD-TC-014778.step1.purchase.json; step 2: test_data/TD-TC-014778.step2.timeout-reversal.json; step 3: test_data/TD-TC-014778.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014779 |  | PASS | step 1: test_data/TD-TC-014779.step1.purchase.json; step 2: test_data/TD-TC-014779.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014780 |  | PASS | step 1: test_data/TD-TC-014780.step1.purchase.json; step 2: test_data/TD-TC-014780.step2.timeout-reversal.json; step 3: test_data/TD-TC-014780.step3.timeout-reversal.json; step 4: test_data/TD-TC-014780.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014781 |  | PASS | step 1: test_data/TD-TC-014781.step1.purchase.json; step 2: test_data/TD-TC-014781.step2.reversal.json; step 3: test_data/TD-TC-014781.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014782 |  | PASS | step 1: test_data/TD-TC-014782.step1.purchase.json; step 2: test_data/TD-TC-014782.step2.timeout-reversal.json; step 3: test_data/TD-TC-014782.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014783 |  | PASS | step 1: test_data/TD-TC-014783.step1.purchase.json; step 2: test_data/TD-TC-014783.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014785 |  | PASS | test_data/TD-TC-014785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014786 |  | PASS | test_data/TD-TC-014786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014788 |  | PASS | test_data/TD-TC-014788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014789 |  | PASS | test_data/TD-TC-014789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014790 |  | PASS | test_data/TD-TC-014790.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014791 |  | PASS | test_data/TD-TC-014791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014793 |  | PASS | test_data/TD-TC-014793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014794 |  | PASS | test_data/TD-TC-014794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014795 |  | PASS | test_data/TD-TC-014795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014796 |  | PASS | test_data/TD-TC-014796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014797 |  | PASS | test_data/TD-TC-014797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014799 |  | PASS | test_data/TD-TC-014799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014800 |  | PASS | test_data/TD-TC-014800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014807 |  | PASS | test_data/TD-TC-014807.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014808 |  | PASS | test_data/TD-TC-014808.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014809 |  | PASS | test_data/TD-TC-014809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014810 |  | PASS | test_data/TD-TC-014810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014811 |  | PASS | test_data/TD-TC-014811.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014812 |  | PASS | step 1: test_data/TD-TC-014812.step1.purchase.json; step 2: test_data/TD-TC-014812.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014813 |  | PASS | step 1: test_data/TD-TC-014813.step1.purchase.json; step 2: test_data/TD-TC-014813.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014814 |  | PASS | step 1: test_data/TD-TC-014814.step1.purchase.json; step 2: test_data/TD-TC-014814.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014815 |  | PASS | step 1: test_data/TD-TC-014815.step1.purchase.json; step 2: test_data/TD-TC-014815.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014816 |  | PASS | step 1: test_data/TD-TC-014816.step1.purchase.json; step 2: test_data/TD-TC-014816.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014817 |  | PASS | step 1: test_data/TD-TC-014817.step1.purchase.json; step 2: test_data/TD-TC-014817.step2.timeout-reversal.json; step 3: test_data/TD-TC-014817.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014818 |  | PASS | step 1: test_data/TD-TC-014818.step1.purchase.json; step 2: test_data/TD-TC-014818.step2.timeout-reversal.json; step 3: test_data/TD-TC-014818.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014819 |  | PASS | step 1: test_data/TD-TC-014819.step1.purchase.json; step 2: test_data/TD-TC-014819.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014820 |  | PASS | step 1: test_data/TD-TC-014820.step1.purchase.json; step 2: test_data/TD-TC-014820.step2.timeout-reversal.json; step 3: test_data/TD-TC-014820.step3.timeout-reversal.json; step 4: test_data/TD-TC-014820.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014821 |  | PASS | step 1: test_data/TD-TC-014821.step1.purchase.json; step 2: test_data/TD-TC-014821.step2.reversal.json; step 3: test_data/TD-TC-014821.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014822 |  | PASS | step 1: test_data/TD-TC-014822.step1.purchase.json; step 2: test_data/TD-TC-014822.step2.timeout-reversal.json; step 3: test_data/TD-TC-014822.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014823 |  | PASS | step 1: test_data/TD-TC-014823.step1.purchase.json; step 2: test_data/TD-TC-014823.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014825 |  | PASS | test_data/TD-TC-014825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014826 |  | PASS | test_data/TD-TC-014826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014828 |  | PASS | test_data/TD-TC-014828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014705 |  | PASS | test_data/TD-TC-014705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014706 |  | PASS | test_data/TD-TC-014706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014707 |  | PASS | test_data/TD-TC-014707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014709 |  | PASS | test_data/TD-TC-014709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014710 |  | PASS | test_data/TD-TC-014710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014711 |  | PASS | test_data/TD-TC-014711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014712 |  | PASS | test_data/TD-TC-014712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014713 |  | PASS | test_data/TD-TC-014713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014715 |  | PASS | test_data/TD-TC-014715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014716 |  | PASS | test_data/TD-TC-014716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014723 |  | PASS | test_data/TD-TC-014723.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014724 |  | PASS | test_data/TD-TC-014724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014725 |  | PASS | test_data/TD-TC-014725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014726 |  | PASS | test_data/TD-TC-014726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014727 |  | PASS | test_data/TD-TC-014727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014728 |  | PASS | test_data/TD-TC-014728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014729 |  | PASS | test_data/TD-TC-014729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014730 |  | PASS | step 1: test_data/TD-TC-014730.step1.purchase.json; step 2: test_data/TD-TC-014730.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014731 |  | PASS | step 1: test_data/TD-TC-014731.step1.purchase.json; step 2: test_data/TD-TC-014731.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014732 |  | PASS | step 1: test_data/TD-TC-014732.step1.purchase.json; step 2: test_data/TD-TC-014732.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014733 |  | PASS | step 1: test_data/TD-TC-014733.step1.purchase.json; step 2: test_data/TD-TC-014733.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014734 |  | PASS | step 1: test_data/TD-TC-014734.step1.purchase.json; step 2: test_data/TD-TC-014734.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014735 |  | PASS | step 1: test_data/TD-TC-014735.step1.purchase.json; step 2: test_data/TD-TC-014735.step2.timeout-reversal.json; step 3: test_data/TD-TC-014735.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014736 |  | PASS | step 1: test_data/TD-TC-014736.step1.purchase.json; step 2: test_data/TD-TC-014736.step2.timeout-reversal.json; step 3: test_data/TD-TC-014736.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014737 |  | PASS | step 1: test_data/TD-TC-014737.step1.purchase.json; step 2: test_data/TD-TC-014737.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014738 |  | PASS | step 1: test_data/TD-TC-014738.step1.purchase.json; step 2: test_data/TD-TC-014738.step2.timeout-reversal.json; step 3: test_data/TD-TC-014738.step3.timeout-reversal.json; step 4: test_data/TD-TC-014738.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014739 |  | PASS | step 1: test_data/TD-TC-014739.step1.purchase.json; step 2: test_data/TD-TC-014739.step2.reversal.json; step 3: test_data/TD-TC-014739.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014740 |  | PASS | step 1: test_data/TD-TC-014740.step1.purchase.json; step 2: test_data/TD-TC-014740.step2.timeout-reversal.json; step 3: test_data/TD-TC-014740.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014741 |  | PASS | step 1: test_data/TD-TC-014741.step1.purchase.json; step 2: test_data/TD-TC-014741.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014744 |  | PASS | test_data/TD-TC-014744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014746 |  | PASS | test_data/TD-TC-014746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014747 |  | PASS | test_data/TD-TC-014747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014748 |  | PASS | test_data/TD-TC-014748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014749 |  | PASS | test_data/TD-TC-014749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014890 |  | PASS | test_data/TD-TC-014890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014891 |  | PASS | test_data/TD-TC-014891.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014892 |  | PASS | test_data/TD-TC-014892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014893 |  | PASS | step 1: test_data/TD-TC-014893.step1.return.json; step 2: test_data/TD-TC-014893.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014894 |  | PASS | step 1: test_data/TD-TC-014894.step1.return.json; step 2: test_data/TD-TC-014894.step2.void-return.json; step 3: test_data/TD-TC-014894.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014895 |  | PASS | step 1: test_data/TD-TC-014895.step1.return.json; step 2: test_data/TD-TC-014895.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014896 |  | PASS | test_data/TD-TC-014896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014897 |  | PASS | test_data/TD-TC-014897.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014898 |  | PASS | test_data/TD-TC-014898.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014899 |  | PASS | test_data/TD-TC-014899.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014900 |  | PASS | step 1: test_data/TD-TC-014900.step1.return.json; step 2: test_data/TD-TC-014900.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014901 |  | PASS | step 1: test_data/TD-TC-014901.step1.return.json; step 2: test_data/TD-TC-014901.step2.void-return.json; step 3: test_data/TD-TC-014901.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014902 |  | PASS | step 1: test_data/TD-TC-014902.step1.return.json; step 2: test_data/TD-TC-014902.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014903 |  | PASS | test_data/TD-TC-014903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014883 |  | PASS | test_data/TD-TC-014883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014884 |  | PASS | test_data/TD-TC-014884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014885 |  | PASS | test_data/TD-TC-014885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014886 |  | PASS | step 1: test_data/TD-TC-014886.step1.return.json; step 2: test_data/TD-TC-014886.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014887 |  | PASS | step 1: test_data/TD-TC-014887.step1.return.json; step 2: test_data/TD-TC-014887.step2.void-return.json; step 3: test_data/TD-TC-014887.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-014888 |  | PASS | step 1: test_data/TD-TC-014888.step1.return.json; step 2: test_data/TD-TC-014888.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2B841B01 | BUYPASS ATL105 ConnectPay Debit | TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-2B841B01 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 ConnectPay Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014847** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014847.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014848** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014848.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014849** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014849.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014850** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014850.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014851** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014851.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014851.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014851.step2.cancellation.json`
  - **TC-014852** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014852.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014852.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014852.step2.completion.json`
  - **TC-014853** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014853.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014853.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014853.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014853.step3.reversal.json`
  - **TC-014854** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014854.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014854.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014854.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014854.step3.timeout-reversal.json`
  - **TC-014855** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014855.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014855.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014855.step2.completion.json`
  - **TC-014856** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014856.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014856.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014856.step2.completion.json`
  - **TC-014857** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014857.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014857.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014857.step2.cancellation.json`
  - **TC-014858** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014858.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014858.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014858.step2.split-tender.json`
  - **TC-014859** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014859.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014859.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014859.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014859.step3.cancellation.json`
  - **TC-014860** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014860.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014860.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014860.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014860.step3.totals.json`
  - **TC-014861** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014861.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014861.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014861.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014861.step3.totals.json`
  - **TC-014862** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014862.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014862.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014862.step2.totals.json`
  - **TC-014863** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014863.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014863.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014863.step2.completion.json`
  - **TC-014864** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe — TC-014864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014864.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014865** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014865.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014866** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014866.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014867** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014867.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014868** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014868.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014869** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014869.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014869.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014869.step2.cancellation.json`
  - **TC-014870** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014870.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014870.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014870.step2.completion.json`
  - **TC-014871** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014871.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014871.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014871.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014871.step3.reversal.json`
  - **TC-014872** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014872.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014872.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014872.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014872.step3.timeout-reversal.json`
  - **TC-014873** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014873.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014873.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014873.step2.completion.json`
  - **TC-014874** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014874.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014874.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014874.step2.completion.json`
  - **TC-014875** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014875.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014875.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014875.step2.cancellation.json`
  - **TC-014876** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014876.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014876.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014876.step2.split-tender.json`
  - **TC-014877** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014877.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014877.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014877.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014877.step3.cancellation.json`
  - **TC-014878** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014878.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014878.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014878.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014878.step3.totals.json`
  - **TC-014879** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014879.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014879.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014879.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014879.step3.totals.json`
  - **TC-014880** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014880.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014880.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014880.step2.totals.json`
  - **TC-014881** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014881.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014881.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014881.step2.completion.json`
  - **TC-014882** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014882.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014919** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device — TC-014919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014919.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014829** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014829.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014830** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014830.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014831** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014831.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014832** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014832.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014833** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014833.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014833.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014833.step2.cancellation.json`
  - **TC-014834** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014834.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014834.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014834.step2.completion.json`
  - **TC-014835** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014835.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014835.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014835.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014835.step3.reversal.json`
  - **TC-014836** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014836.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014836.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014836.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014836.step3.timeout-reversal.json`
  - **TC-014837** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014837.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014837.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014837.step2.completion.json`
  - **TC-014838** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014838.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014838.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014838.step2.completion.json`
  - **TC-014839** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014839.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014839.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014839.step2.cancellation.json`
  - **TC-014840** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014840.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014840.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014840.step2.split-tender.json`
  - **TC-014841** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014841.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014841.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014841.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014841.step3.cancellation.json`
  - **TC-014842** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014842.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014842.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014842.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014842.step3.totals.json`
  - **TC-014843** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014843.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014843.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014843.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014843.step3.totals.json`
  - **TC-014844** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014844.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014844.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014844.step2.totals.json`
  - **TC-014845** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014845.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014845.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014845.step2.completion.json`
  - **TC-014921** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014921.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-014922** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe — TC-014922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014922.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014909** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014909.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014910** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014910.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014911** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014911.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014912** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014912.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014912.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014912.step2.totals.json`
  - **TC-014913** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014913.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014914** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014914.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014915** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014915.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014916** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014916.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014917** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014917.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014917.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014917.step2.totals.json`
  - **TC-014918** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014918.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014904** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe — TC-014904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014905** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe — TC-014905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014905.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014906** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe — TC-014906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014907** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe — TC-014907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014907.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014907.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014907.step2.totals.json`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014750** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014750.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014751** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014751.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014752** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014752.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014754** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014754.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014755** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014755.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014756** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014756.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014757** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014757.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014758** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014758.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014760** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014760.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014761** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014761.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014768** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014768.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014769** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014769.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014770** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014770.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014771** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014771.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014772** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014772.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014772.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014772.step2.reversal.json`
  - **TC-014773** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014773.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014773.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014773.step2.timeout-reversal.json`
  - **TC-014774** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014774.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014774.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014774.step2.void.json`
  - **TC-014775** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014775.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014775.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014775.step2.timeout-reversal.json`
  - **TC-014776** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014776.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014776.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014776.step2.split-tender.json`
  - **TC-014777** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014777.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014777.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014777.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014777.step3.timeout-reversal.json`
  - **TC-014778** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014778.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014778.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014778.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014778.step3.purchase.json`
  - **TC-014779** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014779.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014779.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014779.step2.timeout-reversal.json`
  - **TC-014780** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014780.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014780.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014780.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014780.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014780.step4.timeout-reversal.json`
  - **TC-014781** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014781.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014781.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014781.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014781.step3.totals.json`
  - **TC-014782** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014782.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014782.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014782.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014782.step3.totals.json`
  - **TC-014783** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014783.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014783.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014783.step2.totals.json`
  - **TC-014785** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014785.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014786** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014786.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014788** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014788.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014789** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014789.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014790** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014790.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014791** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014791.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014793** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014793.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014794** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014794.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014795** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014795.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014796** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014796.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014797** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014797.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014799** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014799.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014800** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014800.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014807** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014807.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014808** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014808.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014809** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014809.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014810** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014810.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014811** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014811.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014812** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014812.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014812.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014812.step2.reversal.json`
  - **TC-014813** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014813.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014813.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014813.step2.timeout-reversal.json`
  - **TC-014814** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014814.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014814.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014814.step2.void.json`
  - **TC-014815** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014815.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014815.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014815.step2.timeout-reversal.json`
  - **TC-014816** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014816.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014816.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014816.step2.split-tender.json`
  - **TC-014817** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014817.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014817.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014817.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014817.step3.timeout-reversal.json`
  - **TC-014818** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014818.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014818.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014818.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014818.step3.purchase.json`
  - **TC-014819** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014819.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014819.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014819.step2.timeout-reversal.json`
  - **TC-014820** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014820.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014820.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014820.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014820.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014820.step4.timeout-reversal.json`
  - **TC-014821** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014821.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014821.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014821.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014821.step3.totals.json`
  - **TC-014822** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014822.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014822.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014822.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014822.step3.totals.json`
  - **TC-014823** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014823.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014823.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014823.step2.totals.json`
  - **TC-014825** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014825.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014826** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014826.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014828** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014828.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014705** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014705.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014706** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014706.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014707** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014707.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014709** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014709.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014710** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014710.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014711** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014711.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014712** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014712.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014713** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014713.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014715** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014715.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014716** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014716.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014723** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014723.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014724** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014724.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014725** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014725.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014726** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014726.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014727** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014727.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014728** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014728.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014729** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014729.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014730** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014730.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014730.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014730.step2.reversal.json`
  - **TC-014731** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014731.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014731.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014731.step2.timeout-reversal.json`
  - **TC-014732** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014732.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014732.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014732.step2.void.json`
  - **TC-014733** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014733.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014733.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014733.step2.timeout-reversal.json`
  - **TC-014734** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014734.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014734.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014734.step2.split-tender.json`
  - **TC-014735** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014735.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014735.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014735.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014735.step3.timeout-reversal.json`
  - **TC-014736** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014736.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014736.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014736.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014736.step3.purchase.json`
  - **TC-014737** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014737.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014737.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014737.step2.timeout-reversal.json`
  - **TC-014738** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014738.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014738.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014738.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014738.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014738.step4.timeout-reversal.json`
  - **TC-014739** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014739.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014739.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014739.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014739.step3.totals.json`
  - **TC-014740** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014740.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014740.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014740.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014740.step3.totals.json`
  - **TC-014741** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014741.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014741.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014741.step2.totals.json`
  - **TC-014744** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014744.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014746** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014746.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014747** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014747.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014748** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014748.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014749** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe — TC-014749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014749.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014890** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014890.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014891** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014891.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014892** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014892.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014893** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014893.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014893.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014893.step2.void-return.json`
  - **TC-014894** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014894.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014894.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014894.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014894.step3.totals.json`
  - **TC-014895** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014895.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014895.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014895.step2.totals.json`
  - **TC-014896** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe — TC-014896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014896.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014897** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014897.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014898** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014898.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014899** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014899.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014900** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014900.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014900.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014900.step2.void-return.json`
  - **TC-014901** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014901.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014901.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014901.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014901.step3.totals.json`
  - **TC-014902** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014902.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014902.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014902.step2.totals.json`
  - **TC-014903** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014903.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014883** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe — TC-014883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014883.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014884** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe — TC-014884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014884.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014885** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe — TC-014885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014885.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014886** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe — TC-014886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014886.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014886.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014886.step2.void-return.json`
  - **TC-014887** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe — TC-014887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014887.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014887.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014887.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014887.step3.totals.json`
  - **TC-014888** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe — TC-014888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014888.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014888.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014888.step2.totals.json`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
