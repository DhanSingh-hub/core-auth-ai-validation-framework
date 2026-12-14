# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-04da78958c` · Filter `full-atl105` · Selection `{"network": ["VALERO"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:09:45.017115+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:09:47.254696+00:00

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
| Total scenarios / test cases | 155 / 340 |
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
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003958 |  | PASS | test_data/TD-TC-003958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003959 |  | PASS | test_data/TD-TC-003959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003960 |  | PASS | step 1: test_data/TD-TC-003960.step1.account-verification.json; step 2: test_data/TD-TC-003960.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003961 |  | PASS | test_data/TD-TC-003961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-003970 |  | PASS | test_data/TD-TC-003970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-003971 |  | PASS | test_data/TD-TC-003971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-003972 |  | PASS | step 1: test_data/TD-TC-003972.step1.account-verification.json; step 2: test_data/TD-TC-003972.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-003973 |  | PASS | test_data/TD-TC-003973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-003966 |  | PASS | test_data/TD-TC-003966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-003967 |  | PASS | test_data/TD-TC-003967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-003968 |  | PASS | step 1: test_data/TD-TC-003968.step1.account-verification.json; step 2: test_data/TD-TC-003968.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-003969 |  | PASS | test_data/TD-TC-003969.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-003952 |  | PASS | test_data/TD-TC-003952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-003953 |  | PASS | test_data/TD-TC-003953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-003954 |  | PASS | step 1: test_data/TD-TC-003954.step1.account-verification.json; step 2: test_data/TD-TC-003954.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-003955 |  | PASS | test_data/TD-TC-003955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-003956 |  | PASS | test_data/TD-TC-003956.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-003957 |  | PASS | test_data/TD-TC-003957.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-003962 |  | PASS | test_data/TD-TC-003962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-003963 |  | PASS | test_data/TD-TC-003963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-003964 |  | PASS | step 1: test_data/TD-TC-003964.step1.account-verification.json; step 2: test_data/TD-TC-003964.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-003965 |  | PASS | test_data/TD-TC-003965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003850 |  | PASS | test_data/TD-TC-003850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003851 |  | PASS | test_data/TD-TC-003851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003852 |  | PASS | step 1: test_data/TD-TC-003852.step1.auth-only.json; step 2: test_data/TD-TC-003852.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003853 |  | PASS | step 1: test_data/TD-TC-003853.step1.auth-only.json; step 2: test_data/TD-TC-003853.step2.completion.json; step 3: test_data/TD-TC-003853.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003854 |  | PASS | step 1: test_data/TD-TC-003854.step1.auth-only.json; step 2: test_data/TD-TC-003854.step2.completion.json; step 3: test_data/TD-TC-003854.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003855 |  | PASS | step 1: test_data/TD-TC-003855.step1.auth-only.json; step 2: test_data/TD-TC-003855.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003856 |  | PASS | step 1: test_data/TD-TC-003856.step1.auth-only.json; step 2: test_data/TD-TC-003856.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003857 |  | PASS | step 1: test_data/TD-TC-003857.step1.auth-only.json; step 2: test_data/TD-TC-003857.step2.completion.json; step 3: test_data/TD-TC-003857.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003858 |  | PASS | step 1: test_data/TD-TC-003858.step1.auth-only.json; step 2: test_data/TD-TC-003858.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003859 |  | PASS | step 1: test_data/TD-TC-003859.step1.auth-only.json; step 2: test_data/TD-TC-003859.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003860 |  | PASS | test_data/TD-TC-003860.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003883 |  | PASS | test_data/TD-TC-003883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003884 |  | PASS | test_data/TD-TC-003884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003885 |  | PASS | step 1: test_data/TD-TC-003885.step1.auth-only.json; step 2: test_data/TD-TC-003885.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003886 |  | PASS | step 1: test_data/TD-TC-003886.step1.auth-only.json; step 2: test_data/TD-TC-003886.step2.completion.json; step 3: test_data/TD-TC-003886.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003887 |  | PASS | step 1: test_data/TD-TC-003887.step1.auth-only.json; step 2: test_data/TD-TC-003887.step2.completion.json; step 3: test_data/TD-TC-003887.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003888 |  | PASS | step 1: test_data/TD-TC-003888.step1.auth-only.json; step 2: test_data/TD-TC-003888.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003889 |  | PASS | step 1: test_data/TD-TC-003889.step1.auth-only.json; step 2: test_data/TD-TC-003889.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003890 |  | PASS | step 1: test_data/TD-TC-003890.step1.auth-only.json; step 2: test_data/TD-TC-003890.step2.completion.json; step 3: test_data/TD-TC-003890.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003891 |  | PASS | step 1: test_data/TD-TC-003891.step1.auth-only.json; step 2: test_data/TD-TC-003891.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003892 |  | PASS | step 1: test_data/TD-TC-003892.step1.auth-only.json; step 2: test_data/TD-TC-003892.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003893 |  | PASS | test_data/TD-TC-003893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003811 |  | PASS | test_data/TD-TC-003811.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003812 |  | PASS | test_data/TD-TC-003812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003813 |  | PASS | step 1: test_data/TD-TC-003813.step1.auth-only.json; step 2: test_data/TD-TC-003813.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003814 |  | PASS | step 1: test_data/TD-TC-003814.step1.auth-only.json; step 2: test_data/TD-TC-003814.step2.completion.json; step 3: test_data/TD-TC-003814.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003815 |  | PASS | step 1: test_data/TD-TC-003815.step1.auth-only.json; step 2: test_data/TD-TC-003815.step2.completion.json; step 3: test_data/TD-TC-003815.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003816 |  | PASS | step 1: test_data/TD-TC-003816.step1.auth-only.json; step 2: test_data/TD-TC-003816.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003817 |  | PASS | step 1: test_data/TD-TC-003817.step1.auth-only.json; step 2: test_data/TD-TC-003817.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003818 |  | PASS | step 1: test_data/TD-TC-003818.step1.auth-only.json; step 2: test_data/TD-TC-003818.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003819 |  | PASS | step 1: test_data/TD-TC-003819.step1.auth-only.json; step 2: test_data/TD-TC-003819.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003820 |  | PASS | step 1: test_data/TD-TC-003820.step1.auth-only.json; step 2: test_data/TD-TC-003820.step2.completion.json; step 3: test_data/TD-TC-003820.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003821 |  | PASS | step 1: test_data/TD-TC-003821.step1.auth-only.json; step 2: test_data/TD-TC-003821.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003822 |  | PASS | test_data/TD-TC-003822.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003823 |  | PASS | step 1: test_data/TD-TC-003823.step1.auth-only.json; step 2: test_data/TD-TC-003823.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003825 |  | PASS | test_data/TD-TC-003825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003826 |  | PASS | test_data/TD-TC-003826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003827 |  | PASS | step 1: test_data/TD-TC-003827.step1.auth-only.json; step 2: test_data/TD-TC-003827.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003828 |  | PASS | step 1: test_data/TD-TC-003828.step1.auth-only.json; step 2: test_data/TD-TC-003828.step2.completion.json; step 3: test_data/TD-TC-003828.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003829 |  | PASS | step 1: test_data/TD-TC-003829.step1.auth-only.json; step 2: test_data/TD-TC-003829.step2.completion.json; step 3: test_data/TD-TC-003829.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003830 |  | PASS | step 1: test_data/TD-TC-003830.step1.auth-only.json; step 2: test_data/TD-TC-003830.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003831 |  | PASS | step 1: test_data/TD-TC-003831.step1.auth-only.json; step 2: test_data/TD-TC-003831.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003832 |  | PASS | step 1: test_data/TD-TC-003832.step1.auth-only.json; step 2: test_data/TD-TC-003832.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003833 |  | PASS | step 1: test_data/TD-TC-003833.step1.auth-only.json; step 2: test_data/TD-TC-003833.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003834 |  | PASS | step 1: test_data/TD-TC-003834.step1.auth-only.json; step 2: test_data/TD-TC-003834.step2.completion.json; step 3: test_data/TD-TC-003834.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003835 |  | PASS | step 1: test_data/TD-TC-003835.step1.auth-only.json; step 2: test_data/TD-TC-003835.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003836 |  | PASS | test_data/TD-TC-003836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003837 |  | PASS | step 1: test_data/TD-TC-003837.step1.auth-only.json; step 2: test_data/TD-TC-003837.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003872 |  | PASS | test_data/TD-TC-003872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003873 |  | PASS | test_data/TD-TC-003873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003874 |  | PASS | step 1: test_data/TD-TC-003874.step1.auth-only.json; step 2: test_data/TD-TC-003874.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003875 |  | PASS | step 1: test_data/TD-TC-003875.step1.auth-only.json; step 2: test_data/TD-TC-003875.step2.completion.json; step 3: test_data/TD-TC-003875.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003876 |  | PASS | step 1: test_data/TD-TC-003876.step1.auth-only.json; step 2: test_data/TD-TC-003876.step2.completion.json; step 3: test_data/TD-TC-003876.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003877 |  | PASS | step 1: test_data/TD-TC-003877.step1.auth-only.json; step 2: test_data/TD-TC-003877.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003878 |  | PASS | step 1: test_data/TD-TC-003878.step1.auth-only.json; step 2: test_data/TD-TC-003878.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003879 |  | PASS | step 1: test_data/TD-TC-003879.step1.auth-only.json; step 2: test_data/TD-TC-003879.step2.completion.json; step 3: test_data/TD-TC-003879.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003880 |  | PASS | step 1: test_data/TD-TC-003880.step1.auth-only.json; step 2: test_data/TD-TC-003880.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003881 |  | PASS | step 1: test_data/TD-TC-003881.step1.auth-only.json; step 2: test_data/TD-TC-003881.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003882 |  | PASS | test_data/TD-TC-003882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003839 |  | PASS | test_data/TD-TC-003839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003840 |  | PASS | test_data/TD-TC-003840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003841 |  | PASS | step 1: test_data/TD-TC-003841.step1.auth-only.json; step 2: test_data/TD-TC-003841.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003842 |  | PASS | step 1: test_data/TD-TC-003842.step1.auth-only.json; step 2: test_data/TD-TC-003842.step2.completion.json; step 3: test_data/TD-TC-003842.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003843 |  | PASS | step 1: test_data/TD-TC-003843.step1.auth-only.json; step 2: test_data/TD-TC-003843.step2.completion.json; step 3: test_data/TD-TC-003843.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003844 |  | PASS | step 1: test_data/TD-TC-003844.step1.auth-only.json; step 2: test_data/TD-TC-003844.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003845 |  | PASS | step 1: test_data/TD-TC-003845.step1.auth-only.json; step 2: test_data/TD-TC-003845.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003846 |  | PASS | step 1: test_data/TD-TC-003846.step1.auth-only.json; step 2: test_data/TD-TC-003846.step2.completion.json; step 3: test_data/TD-TC-003846.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003847 |  | PASS | step 1: test_data/TD-TC-003847.step1.auth-only.json; step 2: test_data/TD-TC-003847.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003848 |  | PASS | step 1: test_data/TD-TC-003848.step1.auth-only.json; step 2: test_data/TD-TC-003848.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003861 |  | PASS | test_data/TD-TC-003861.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003862 |  | PASS | test_data/TD-TC-003862.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003863 |  | PASS | step 1: test_data/TD-TC-003863.step1.auth-only.json; step 2: test_data/TD-TC-003863.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003864 |  | PASS | step 1: test_data/TD-TC-003864.step1.auth-only.json; step 2: test_data/TD-TC-003864.step2.completion.json; step 3: test_data/TD-TC-003864.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003865 |  | PASS | step 1: test_data/TD-TC-003865.step1.auth-only.json; step 2: test_data/TD-TC-003865.step2.completion.json; step 3: test_data/TD-TC-003865.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003866 |  | PASS | step 1: test_data/TD-TC-003866.step1.auth-only.json; step 2: test_data/TD-TC-003866.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003867 |  | PASS | step 1: test_data/TD-TC-003867.step1.auth-only.json; step 2: test_data/TD-TC-003867.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003868 |  | PASS | step 1: test_data/TD-TC-003868.step1.auth-only.json; step 2: test_data/TD-TC-003868.step2.completion.json; step 3: test_data/TD-TC-003868.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003869 |  | PASS | step 1: test_data/TD-TC-003869.step1.auth-only.json; step 2: test_data/TD-TC-003869.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003870 |  | PASS | step 1: test_data/TD-TC-003870.step1.auth-only.json; step 2: test_data/TD-TC-003870.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL | business_scenario | request | TC-003871 |  | PASS | test_data/TD-TC-003871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003894 |  | PASS | test_data/TD-TC-003894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003895 |  | PASS | test_data/TD-TC-003895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003896 |  | PASS | step 1: test_data/TD-TC-003896.step1.moto-auth-only.json; step 2: test_data/TD-TC-003896.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003897 |  | PASS | step 1: test_data/TD-TC-003897.step1.moto-auth-only.json; step 2: test_data/TD-TC-003897.step2.completion.json; step 3: test_data/TD-TC-003897.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003898 |  | PASS | step 1: test_data/TD-TC-003898.step1.moto-auth-only.json; step 2: test_data/TD-TC-003898.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003899 |  | PASS | step 1: test_data/TD-TC-003899.step1.moto-auth-only.json; step 2: test_data/TD-TC-003899.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003900 |  | PASS | test_data/TD-TC-003900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003901 |  | PASS | test_data/TD-TC-003901.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003902 |  | PASS | test_data/TD-TC-003902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003903 |  | PASS | test_data/TD-TC-003903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003904 |  | PASS | test_data/TD-TC-003904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003905 |  | PASS | test_data/TD-TC-003905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003906 |  | PASS | test_data/TD-TC-003906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003907 |  | PASS | test_data/TD-TC-003907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003800 |  | PASS | test_data/TD-TC-003800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003801 |  | PASS | test_data/TD-TC-003801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003802 |  | PASS | step 1: test_data/TD-TC-003802.step1.moto-purchase.json; step 2: test_data/TD-TC-003802.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003803 |  | PASS | step 1: test_data/TD-TC-003803.step1.moto-purchase.json; step 2: test_data/TD-TC-003803.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003804 |  | PASS | step 1: test_data/TD-TC-003804.step1.moto-purchase.json; step 2: test_data/TD-TC-003804.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003805 |  | PASS | step 1: test_data/TD-TC-003805.step1.moto-purchase.json; step 2: test_data/TD-TC-003805.step2.timeout-reversal.json; step 3: test_data/TD-TC-003805.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003806 |  | PASS | step 1: test_data/TD-TC-003806.step1.moto-purchase.json; step 2: test_data/TD-TC-003806.step2.moto-reversal.json; step 3: test_data/TD-TC-003806.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003807 |  | PASS | step 1: test_data/TD-TC-003807.step1.moto-purchase.json; step 2: test_data/TD-TC-003807.step2.timeout-reversal.json; step 3: test_data/TD-TC-003807.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003808 |  | PASS | step 1: test_data/TD-TC-003808.step1.moto-purchase.json; step 2: test_data/TD-TC-003808.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003809 |  | PASS | test_data/TD-TC-003809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003810 |  | PASS | test_data/TD-TC-003810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003674 |  | PASS | test_data/TD-TC-003674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003675 |  | PASS | test_data/TD-TC-003675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003677 |  | PASS | test_data/TD-TC-003677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003678 |  | PASS | test_data/TD-TC-003678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003679 |  | PASS | test_data/TD-TC-003679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003681 |  | PASS | test_data/TD-TC-003681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003682 |  | PASS | test_data/TD-TC-003682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003686 |  | PASS | test_data/TD-TC-003686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003687 |  | PASS | test_data/TD-TC-003687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003688 |  | PASS | test_data/TD-TC-003688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003689 |  | PASS | step 1: test_data/TD-TC-003689.step1.purchase.json; step 2: test_data/TD-TC-003689.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003690 |  | PASS | step 1: test_data/TD-TC-003690.step1.purchase.json; step 2: test_data/TD-TC-003690.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003691 |  | PASS | step 1: test_data/TD-TC-003691.step1.purchase.json; step 2: test_data/TD-TC-003691.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003692 |  | PASS | step 1: test_data/TD-TC-003692.step1.purchase.json; step 2: test_data/TD-TC-003692.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003693 |  | PASS | step 1: test_data/TD-TC-003693.step1.purchase.json; step 2: test_data/TD-TC-003693.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003694 |  | PASS | step 1: test_data/TD-TC-003694.step1.purchase.json; step 2: test_data/TD-TC-003694.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003695 |  | PASS | step 1: test_data/TD-TC-003695.step1.purchase.json; step 2: test_data/TD-TC-003695.step2.timeout-reversal.json; step 3: test_data/TD-TC-003695.step3.timeout-reversal.json; step 4: test_data/TD-TC-003695.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003696 |  | PASS | step 1: test_data/TD-TC-003696.step1.purchase.json; step 2: test_data/TD-TC-003696.step2.reversal.json; step 3: test_data/TD-TC-003696.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003697 |  | PASS | step 1: test_data/TD-TC-003697.step1.purchase.json; step 2: test_data/TD-TC-003697.step2.timeout-reversal.json; step 3: test_data/TD-TC-003697.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003698 |  | PASS | step 1: test_data/TD-TC-003698.step1.purchase.json; step 2: test_data/TD-TC-003698.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003701 |  | PASS | test_data/TD-TC-003701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003702 |  | PASS | test_data/TD-TC-003702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003704 |  | PASS | test_data/TD-TC-003704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003768 |  | PASS | test_data/TD-TC-003768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003769 |  | PASS | test_data/TD-TC-003769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003771 |  | PASS | test_data/TD-TC-003771.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003772 |  | PASS | test_data/TD-TC-003772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003773 |  | PASS | test_data/TD-TC-003773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003775 |  | PASS | test_data/TD-TC-003775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003776 |  | PASS | test_data/TD-TC-003776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003780 |  | PASS | test_data/TD-TC-003780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003781 |  | PASS | test_data/TD-TC-003781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003782 |  | PASS | test_data/TD-TC-003782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003783 |  | PASS | test_data/TD-TC-003783.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003784 |  | PASS | step 1: test_data/TD-TC-003784.step1.purchase.json; step 2: test_data/TD-TC-003784.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003785 |  | PASS | step 1: test_data/TD-TC-003785.step1.purchase.json; step 2: test_data/TD-TC-003785.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003786 |  | PASS | step 1: test_data/TD-TC-003786.step1.purchase.json; step 2: test_data/TD-TC-003786.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003787 |  | PASS | step 1: test_data/TD-TC-003787.step1.purchase.json; step 2: test_data/TD-TC-003787.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003788 |  | PASS | step 1: test_data/TD-TC-003788.step1.purchase.json; step 2: test_data/TD-TC-003788.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003789 |  | PASS | step 1: test_data/TD-TC-003789.step1.purchase.json; step 2: test_data/TD-TC-003789.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003790 |  | PASS | step 1: test_data/TD-TC-003790.step1.purchase.json; step 2: test_data/TD-TC-003790.step2.timeout-reversal.json; step 3: test_data/TD-TC-003790.step3.timeout-reversal.json; step 4: test_data/TD-TC-003790.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003791 |  | PASS | step 1: test_data/TD-TC-003791.step1.purchase.json; step 2: test_data/TD-TC-003791.step2.reversal.json; step 3: test_data/TD-TC-003791.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003792 |  | PASS | step 1: test_data/TD-TC-003792.step1.purchase.json; step 2: test_data/TD-TC-003792.step2.timeout-reversal.json; step 3: test_data/TD-TC-003792.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003793 |  | PASS | step 1: test_data/TD-TC-003793.step1.purchase.json; step 2: test_data/TD-TC-003793.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003796 |  | PASS | test_data/TD-TC-003796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003797 |  | PASS | test_data/TD-TC-003797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003799 |  | PASS | test_data/TD-TC-003799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003573 |  | PASS | test_data/TD-TC-003573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003574 |  | PASS | test_data/TD-TC-003574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003576 |  | PASS | test_data/TD-TC-003576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003577 |  | PASS | test_data/TD-TC-003577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003578 |  | PASS | test_data/TD-TC-003578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003580 |  | PASS | test_data/TD-TC-003580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003581 |  | PASS | test_data/TD-TC-003581.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003585 |  | PASS | test_data/TD-TC-003585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003586 |  | PASS | test_data/TD-TC-003586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003587 |  | PASS | test_data/TD-TC-003587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003588 |  | PASS | test_data/TD-TC-003588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003590 |  | PASS | step 1: test_data/TD-TC-003590.step1.purchase.json; step 2: test_data/TD-TC-003590.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003591 |  | PASS | step 1: test_data/TD-TC-003591.step1.purchase.json; step 2: test_data/TD-TC-003591.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003592 |  | PASS | step 1: test_data/TD-TC-003592.step1.purchase.json; step 2: test_data/TD-TC-003592.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003593 |  | PASS | step 1: test_data/TD-TC-003593.step1.purchase.json; step 2: test_data/TD-TC-003593.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003594 |  | PASS | step 1: test_data/TD-TC-003594.step1.purchase.json; step 2: test_data/TD-TC-003594.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003595 |  | PASS | step 1: test_data/TD-TC-003595.step1.purchase.json; step 2: test_data/TD-TC-003595.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003596 |  | PASS | step 1: test_data/TD-TC-003596.step1.purchase.json; step 2: test_data/TD-TC-003596.step2.timeout-reversal.json; step 3: test_data/TD-TC-003596.step3.timeout-reversal.json; step 4: test_data/TD-TC-003596.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003597 |  | PASS | step 1: test_data/TD-TC-003597.step1.purchase.json; step 2: test_data/TD-TC-003597.step2.reversal.json; step 3: test_data/TD-TC-003597.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003598 |  | PASS | step 1: test_data/TD-TC-003598.step1.purchase.json; step 2: test_data/TD-TC-003598.step2.timeout-reversal.json; step 3: test_data/TD-TC-003598.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003599 |  | PASS | step 1: test_data/TD-TC-003599.step1.purchase.json; step 2: test_data/TD-TC-003599.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003603 |  | PASS | test_data/TD-TC-003603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003605 |  | PASS | test_data/TD-TC-003605.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003978 |  | PASS | test_data/TD-TC-003978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-003980 |  | PASS | test_data/TD-TC-003980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003606 |  | PASS | test_data/TD-TC-003606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003607 |  | PASS | test_data/TD-TC-003607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003609 |  | PASS | test_data/TD-TC-003609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003610 |  | PASS | test_data/TD-TC-003610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003611 |  | PASS | test_data/TD-TC-003611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003613 |  | PASS | test_data/TD-TC-003613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003614 |  | PASS | test_data/TD-TC-003614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003618 |  | PASS | test_data/TD-TC-003618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003619 |  | PASS | test_data/TD-TC-003619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003620 |  | PASS | test_data/TD-TC-003620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003622 |  | PASS | step 1: test_data/TD-TC-003622.step1.purchase.json; step 2: test_data/TD-TC-003622.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003623 |  | PASS | step 1: test_data/TD-TC-003623.step1.purchase.json; step 2: test_data/TD-TC-003623.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003624 |  | PASS | step 1: test_data/TD-TC-003624.step1.purchase.json; step 2: test_data/TD-TC-003624.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003625 |  | PASS | step 1: test_data/TD-TC-003625.step1.purchase.json; step 2: test_data/TD-TC-003625.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003626 |  | PASS | step 1: test_data/TD-TC-003626.step1.purchase.json; step 2: test_data/TD-TC-003626.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003627 |  | PASS | step 1: test_data/TD-TC-003627.step1.purchase.json; step 2: test_data/TD-TC-003627.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003628 |  | PASS | step 1: test_data/TD-TC-003628.step1.purchase.json; step 2: test_data/TD-TC-003628.step2.timeout-reversal.json; step 3: test_data/TD-TC-003628.step3.timeout-reversal.json; step 4: test_data/TD-TC-003628.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003629 |  | PASS | step 1: test_data/TD-TC-003629.step1.purchase.json; step 2: test_data/TD-TC-003629.step2.reversal.json; step 3: test_data/TD-TC-003629.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003630 |  | PASS | step 1: test_data/TD-TC-003630.step1.purchase.json; step 2: test_data/TD-TC-003630.step2.timeout-reversal.json; step 3: test_data/TD-TC-003630.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003631 |  | PASS | step 1: test_data/TD-TC-003631.step1.purchase.json; step 2: test_data/TD-TC-003631.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003635 |  | PASS | test_data/TD-TC-003635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003637 |  | PASS | test_data/TD-TC-003637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003977 |  | PASS | test_data/TD-TC-003977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003737 |  | PASS | test_data/TD-TC-003737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003738 |  | PASS | test_data/TD-TC-003738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003740 |  | PASS | test_data/TD-TC-003740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003741 |  | PASS | test_data/TD-TC-003741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003742 |  | PASS | test_data/TD-TC-003742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003744 |  | PASS | test_data/TD-TC-003744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003745 |  | PASS | test_data/TD-TC-003745.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003749 |  | PASS | test_data/TD-TC-003749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003750 |  | PASS | test_data/TD-TC-003750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003751 |  | PASS | test_data/TD-TC-003751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003752 |  | PASS | step 1: test_data/TD-TC-003752.step1.purchase.json; step 2: test_data/TD-TC-003752.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003753 |  | PASS | step 1: test_data/TD-TC-003753.step1.purchase.json; step 2: test_data/TD-TC-003753.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003754 |  | PASS | step 1: test_data/TD-TC-003754.step1.purchase.json; step 2: test_data/TD-TC-003754.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003755 |  | PASS | step 1: test_data/TD-TC-003755.step1.purchase.json; step 2: test_data/TD-TC-003755.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003756 |  | PASS | step 1: test_data/TD-TC-003756.step1.purchase.json; step 2: test_data/TD-TC-003756.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003757 |  | PASS | step 1: test_data/TD-TC-003757.step1.purchase.json; step 2: test_data/TD-TC-003757.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003758 |  | PASS | step 1: test_data/TD-TC-003758.step1.purchase.json; step 2: test_data/TD-TC-003758.step2.timeout-reversal.json; step 3: test_data/TD-TC-003758.step3.timeout-reversal.json; step 4: test_data/TD-TC-003758.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003759 |  | PASS | step 1: test_data/TD-TC-003759.step1.purchase.json; step 2: test_data/TD-TC-003759.step2.reversal.json; step 3: test_data/TD-TC-003759.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003760 |  | PASS | step 1: test_data/TD-TC-003760.step1.purchase.json; step 2: test_data/TD-TC-003760.step2.timeout-reversal.json; step 3: test_data/TD-TC-003760.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003761 |  | PASS | step 1: test_data/TD-TC-003761.step1.purchase.json; step 2: test_data/TD-TC-003761.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003764 |  | PASS | test_data/TD-TC-003764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003765 |  | PASS | test_data/TD-TC-003765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-003767 |  | PASS | test_data/TD-TC-003767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003638 |  | PASS | test_data/TD-TC-003638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003639 |  | PASS | test_data/TD-TC-003639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003641 |  | PASS | test_data/TD-TC-003641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003642 |  | PASS | test_data/TD-TC-003642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003643 |  | PASS | test_data/TD-TC-003643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003645 |  | PASS | test_data/TD-TC-003645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003646 |  | PASS | test_data/TD-TC-003646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003650 |  | PASS | test_data/TD-TC-003650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003651 |  | PASS | test_data/TD-TC-003651.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003652 |  | PASS | test_data/TD-TC-003652.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003653 |  | PASS | test_data/TD-TC-003653.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003654 |  | PASS | test_data/TD-TC-003654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003655 |  | PASS | test_data/TD-TC-003655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003656 |  | PASS | step 1: test_data/TD-TC-003656.step1.purchase.json; step 2: test_data/TD-TC-003656.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003657 |  | PASS | step 1: test_data/TD-TC-003657.step1.purchase.json; step 2: test_data/TD-TC-003657.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003658 |  | PASS | step 1: test_data/TD-TC-003658.step1.purchase.json; step 2: test_data/TD-TC-003658.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003659 |  | PASS | step 1: test_data/TD-TC-003659.step1.purchase.json; step 2: test_data/TD-TC-003659.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003660 |  | PASS | step 1: test_data/TD-TC-003660.step1.purchase.json; step 2: test_data/TD-TC-003660.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003661 |  | PASS | step 1: test_data/TD-TC-003661.step1.purchase.json; step 2: test_data/TD-TC-003661.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003662 |  | PASS | step 1: test_data/TD-TC-003662.step1.purchase.json; step 2: test_data/TD-TC-003662.step2.timeout-reversal.json; step 3: test_data/TD-TC-003662.step3.timeout-reversal.json; step 4: test_data/TD-TC-003662.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003663 |  | PASS | step 1: test_data/TD-TC-003663.step1.purchase.json; step 2: test_data/TD-TC-003663.step2.reversal.json; step 3: test_data/TD-TC-003663.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003664 |  | PASS | step 1: test_data/TD-TC-003664.step1.purchase.json; step 2: test_data/TD-TC-003664.step2.timeout-reversal.json; step 3: test_data/TD-TC-003664.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003665 |  | PASS | step 1: test_data/TD-TC-003665.step1.purchase.json; step 2: test_data/TD-TC-003665.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003669 |  | PASS | test_data/TD-TC-003669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003671 |  | PASS | test_data/TD-TC-003671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003672 |  | PASS | test_data/TD-TC-003672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-003673 |  | PASS | test_data/TD-TC-003673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003705 |  | PASS | test_data/TD-TC-003705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003706 |  | PASS | test_data/TD-TC-003706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003708 |  | PASS | test_data/TD-TC-003708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003709 |  | PASS | test_data/TD-TC-003709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003710 |  | PASS | test_data/TD-TC-003710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003712 |  | PASS | test_data/TD-TC-003712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003713 |  | PASS | test_data/TD-TC-003713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003717 |  | PASS | test_data/TD-TC-003717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003718 |  | PASS | test_data/TD-TC-003718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003719 |  | PASS | test_data/TD-TC-003719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003720 |  | PASS | test_data/TD-TC-003720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003721 |  | PASS | step 1: test_data/TD-TC-003721.step1.purchase.json; step 2: test_data/TD-TC-003721.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003722 |  | PASS | step 1: test_data/TD-TC-003722.step1.purchase.json; step 2: test_data/TD-TC-003722.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003723 |  | PASS | step 1: test_data/TD-TC-003723.step1.purchase.json; step 2: test_data/TD-TC-003723.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003724 |  | PASS | step 1: test_data/TD-TC-003724.step1.purchase.json; step 2: test_data/TD-TC-003724.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003725 |  | PASS | step 1: test_data/TD-TC-003725.step1.purchase.json; step 2: test_data/TD-TC-003725.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003726 |  | PASS | step 1: test_data/TD-TC-003726.step1.purchase.json; step 2: test_data/TD-TC-003726.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003727 |  | PASS | step 1: test_data/TD-TC-003727.step1.purchase.json; step 2: test_data/TD-TC-003727.step2.timeout-reversal.json; step 3: test_data/TD-TC-003727.step3.timeout-reversal.json; step 4: test_data/TD-TC-003727.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003728 |  | PASS | step 1: test_data/TD-TC-003728.step1.purchase.json; step 2: test_data/TD-TC-003728.step2.reversal.json; step 3: test_data/TD-TC-003728.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003729 |  | PASS | step 1: test_data/TD-TC-003729.step1.purchase.json; step 2: test_data/TD-TC-003729.step2.timeout-reversal.json; step 3: test_data/TD-TC-003729.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003730 |  | PASS | step 1: test_data/TD-TC-003730.step1.purchase.json; step 2: test_data/TD-TC-003730.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003733 |  | PASS | test_data/TD-TC-003733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003734 |  | PASS | test_data/TD-TC-003734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL | business_scenario | request | TC-003736 |  | PASS | test_data/TD-TC-003736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003928 |  | PASS | test_data/TD-TC-003928.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003929 |  | PASS | test_data/TD-TC-003929.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003930 |  | PASS | step 1: test_data/TD-TC-003930.step1.return.json; step 2: test_data/TD-TC-003930.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003931 |  | PASS | step 1: test_data/TD-TC-003931.step1.return.json; step 2: test_data/TD-TC-003931.step2.void-return.json; step 3: test_data/TD-TC-003931.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003932 |  | PASS | step 1: test_data/TD-TC-003932.step1.return.json; step 2: test_data/TD-TC-003932.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003933 |  | PASS | test_data/TD-TC-003933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003946 |  | PASS | test_data/TD-TC-003946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003947 |  | PASS | test_data/TD-TC-003947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003948 |  | PASS | step 1: test_data/TD-TC-003948.step1.return.json; step 2: test_data/TD-TC-003948.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003949 |  | PASS | step 1: test_data/TD-TC-003949.step1.return.json; step 2: test_data/TD-TC-003949.step2.void-return.json; step 3: test_data/TD-TC-003949.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003950 |  | PASS | step 1: test_data/TD-TC-003950.step1.return.json; step 2: test_data/TD-TC-003950.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003951 |  | PASS | test_data/TD-TC-003951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003908 |  | PASS | test_data/TD-TC-003908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003909 |  | PASS | test_data/TD-TC-003909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003910 |  | PASS | step 1: test_data/TD-TC-003910.step1.return.json; step 2: test_data/TD-TC-003910.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003911 |  | PASS | step 1: test_data/TD-TC-003911.step1.return.json; step 2: test_data/TD-TC-003911.step2.void-return.json; step 3: test_data/TD-TC-003911.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003912 |  | PASS | step 1: test_data/TD-TC-003912.step1.return.json; step 2: test_data/TD-TC-003912.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003913 |  | PASS | test_data/TD-TC-003913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003975 |  | PASS | test_data/TD-TC-003975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003976 |  | PASS | test_data/TD-TC-003976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT | business_scenario | request | TC-003979 |  | PASS | test_data/TD-TC-003979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003915 |  | PASS | test_data/TD-TC-003915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003916 |  | PASS | test_data/TD-TC-003916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003917 |  | PASS | step 1: test_data/TD-TC-003917.step1.return.json; step 2: test_data/TD-TC-003917.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003918 |  | PASS | step 1: test_data/TD-TC-003918.step1.return.json; step 2: test_data/TD-TC-003918.step2.void-return.json; step 3: test_data/TD-TC-003918.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003919 |  | PASS | step 1: test_data/TD-TC-003919.step1.return.json; step 2: test_data/TD-TC-003919.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003920 |  | PASS | test_data/TD-TC-003920.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK | business_scenario | request | TC-003940 |  | PASS | test_data/TD-TC-003940.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK | business_scenario | request | TC-003941 |  | PASS | test_data/TD-TC-003941.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK | business_scenario | request | TC-003942 |  | PASS | step 1: test_data/TD-TC-003942.step1.return.json; step 2: test_data/TD-TC-003942.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK | business_scenario | request | TC-003943 |  | PASS | step 1: test_data/TD-TC-003943.step1.return.json; step 2: test_data/TD-TC-003943.step2.void-return.json; step 3: test_data/TD-TC-003943.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK | business_scenario | request | TC-003944 |  | PASS | step 1: test_data/TD-TC-003944.step1.return.json; step 2: test_data/TD-TC-003944.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK | business_scenario | request | TC-003945 |  | PASS | test_data/TD-TC-003945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003922 |  | PASS | test_data/TD-TC-003922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003923 |  | PASS | test_data/TD-TC-003923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003924 |  | PASS | step 1: test_data/TD-TC-003924.step1.return.json; step 2: test_data/TD-TC-003924.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003925 |  | PASS | step 1: test_data/TD-TC-003925.step1.return.json; step 2: test_data/TD-TC-003925.step2.void-return.json; step 3: test_data/TD-TC-003925.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE | business_scenario | request | TC-003926 |  | PASS | step 1: test_data/TD-TC-003926.step1.return.json; step 2: test_data/TD-TC-003926.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL | business_scenario | request | TC-003934 |  | PASS | test_data/TD-TC-003934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL | business_scenario | request | TC-003935 |  | PASS | test_data/TD-TC-003935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL | business_scenario | request | TC-003936 |  | PASS | step 1: test_data/TD-TC-003936.step1.return.json; step 2: test_data/TD-TC-003936.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL | business_scenario | request | TC-003937 |  | PASS | step 1: test_data/TD-TC-003937.step1.return.json; step 2: test_data/TD-TC-003937.step2.void-return.json; step 3: test_data/TD-TC-003937.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL | business_scenario | request | TC-003938 |  | PASS | step 1: test_data/TD-TC-003938.step1.return.json; step 2: test_data/TD-TC-003938.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL | business_scenario | request | TC-003939 |  | PASS | test_data/TD-TC-003939.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD273518 | BUYPASS ATL105 Valero Proprietary | TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-CD273518 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Valero Proprietary
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003958** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe — TC-003958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003958.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003959** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe — TC-003959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003959.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A055` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003960** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe — TC-003960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003960.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-003960.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003960.step2.totals.json`
  - **TC-003961** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe — TC-003961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003961.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003970** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device — TC-003970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003970.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003971** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device — TC-003971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003971.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A055` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003972** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device — TC-003972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003972.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-003972.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003972.step2.totals.json`
  - **TC-003973** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device — TC-003973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003973.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003966** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback — TC-003966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003966.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003967** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback — TC-003967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003967.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A055` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003968** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback — TC-003968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003968.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-003968.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003968.step2.totals.json`
  - **TC-003969** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback — TC-003969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003969.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003952** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe — TC-003952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003952.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003953** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe — TC-003953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003953.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A055` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003954** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe — TC-003954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003954.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-003954.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003954.step2.totals.json`
  - **TC-003955** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe — TC-003955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003955.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003956** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe — TC-003956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003956.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003957** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe — TC-003957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003957.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003962** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed — TC-003962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003962.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003963** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed — TC-003963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003963.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A055` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003964** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed — TC-003964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003964.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-003964.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003964.step2.totals.json`
  - **TC-003965** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed — TC-003965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003965.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A050` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003850** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003850.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003851** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003851.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003852** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003852.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003852.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003852.step2.completion.json`
  - **TC-003853** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003853.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003853.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003853.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003853.step3.reversal.json`
  - **TC-003854** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003854.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003854.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003854.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003854.step3.timeout-reversal.json`
  - **TC-003855** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003855.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003855.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003855.step2.completion.json`
  - **TC-003856** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003856.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003856.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003856.step2.completion.json`
  - **TC-003857** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003857.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003857.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003857.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003857.step3.totals.json`
  - **TC-003858** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003858.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003858.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003858.step2.totals.json`
  - **TC-003859** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003859.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003859.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003859.step2.completion.json`
  - **TC-003860** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe — TC-003860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003860.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003883** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003883.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003884** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003884.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003885** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003885.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003885.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003885.step2.completion.json`
  - **TC-003886** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003886.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003886.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003886.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003886.step3.reversal.json`
  - **TC-003887** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003887.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003887.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003887.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003887.step3.timeout-reversal.json`
  - **TC-003888** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003888.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003888.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003888.step2.completion.json`
  - **TC-003889** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003889.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003889.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003889.step2.completion.json`
  - **TC-003890** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003890.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003890.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003890.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003890.step3.totals.json`
  - **TC-003891** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003891.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003891.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003891.step2.totals.json`
  - **TC-003892** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003892.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003892.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003892.step2.completion.json`
  - **TC-003893** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-003893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003893.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003811** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003811.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003812** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003812.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003813** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003813.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003813.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003813.step2.completion.json`
  - **TC-003814** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003814.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003814.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003814.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003814.step3.reversal.json`
  - **TC-003815** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003815.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003815.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003815.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003815.step3.timeout-reversal.json`
  - **TC-003816** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003816.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003816.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003816.step2.completion.json`
  - **TC-003817** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003817.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003817.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003817.step2.completion.json`
  - **TC-003818** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003818.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003818.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003818.step2.completion.json`
  - **TC-003819** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003819.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003819.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003819.step2.completion.json`
  - **TC-003820** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003820.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003820.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003820.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003820.step3.totals.json`
  - **TC-003821** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003821.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003821.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003821.step2.totals.json`
  - **TC-003822** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003822.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003823** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip — TC-003823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003823.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003823.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003823.step2.completion.json`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003825** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003825.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003826** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003826.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003827** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003827.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003827.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003827.step2.completion.json`
  - **TC-003828** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003828.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003828.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003828.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003828.step3.reversal.json`
  - **TC-003829** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003829.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003829.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003829.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003829.step3.timeout-reversal.json`
  - **TC-003830** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003830.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003830.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003830.step2.completion.json`
  - **TC-003831** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003831.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003831.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003831.step2.completion.json`
  - **TC-003832** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003832.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003832.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003832.step2.completion.json`
  - **TC-003833** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003833.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003833.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003833.step2.completion.json`
  - **TC-003834** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003834.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003834.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003834.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003834.step3.totals.json`
  - **TC-003835** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003835.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003835.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003835.step2.totals.json`
  - **TC-003836** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003836.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003837** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip — TC-003837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003837.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003837.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003837.step2.completion.json`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003872** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003872.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003873** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003873.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003874** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003874.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003874.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003874.step2.completion.json`
  - **TC-003875** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003875.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003875.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003875.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003875.step3.reversal.json`
  - **TC-003876** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003876.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003876.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003876.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003876.step3.timeout-reversal.json`
  - **TC-003877** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003877.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003877.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003877.step2.completion.json`
  - **TC-003878** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003878.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003878.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003878.step2.completion.json`
  - **TC-003879** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003879.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003879.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003879.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003879.step3.totals.json`
  - **TC-003880** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003880.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003880.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003880.step2.totals.json`
  - **TC-003881** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003881.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003881.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003881.step2.completion.json`
  - **TC-003882** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback — TC-003882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003882.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003839** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003839.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003840** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003840.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003841** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003841.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003841.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003841.step2.completion.json`
  - **TC-003842** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003842.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003842.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003842.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003842.step3.reversal.json`
  - **TC-003843** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003843.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003843.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003843.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003843.step3.timeout-reversal.json`
  - **TC-003844** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003844.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003844.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003844.step2.completion.json`
  - **TC-003845** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003845.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003845.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003845.step2.completion.json`
  - **TC-003846** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003846.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003846.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003846.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003846.step3.totals.json`
  - **TC-003847** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003847.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003847.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003847.step2.totals.json`
  - **TC-003848** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe — TC-003848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003848.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003848.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003848.step2.completion.json`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003861** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003861.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003862** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003862.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003863** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003863.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003863.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003863.step2.completion.json`
  - **TC-003864** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003864.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003864.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003864.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003864.step3.reversal.json`
  - **TC-003865** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003865.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003865.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003865.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003865.step3.timeout-reversal.json`
  - **TC-003866** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003866.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003866.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003866.step2.completion.json`
  - **TC-003867** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003867.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003867.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003867.step2.completion.json`
  - **TC-003868** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003868.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003868.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003868.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003868.step3.totals.json`
  - **TC-003869** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003869.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003869.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003869.step2.totals.json`
  - **TC-003870** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003870.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003870.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003870.step2.completion.json`
  - **TC-003871** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed — TC-003871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003871.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003894** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003894.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003895** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003895.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003896** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003896.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003896.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003896.step2.completion.json`
  - **TC-003897** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003897.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003897.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003897.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003897.step3.totals.json`
  - **TC-003898** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003898.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003898.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003898.step2.totals.json`
  - **TC-003899** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003899.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003899.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003899.step2.completion.json`
  - **TC-003900** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003900.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003901** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003901.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003902** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003902.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003903** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003903.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003904** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003905** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003905.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003906** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003907** — BUYPASS ATL105 Valero Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-003907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003907.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003800** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003800.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003801** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003801.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003802** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003802.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003802.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-003802.step2.moto-reversal.json`
  - **TC-003803** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003803.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003803.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003803.step2.timeout-reversal.json`
  - **TC-003804** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003804.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003804.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003804.step2.timeout-reversal.json`
  - **TC-003805** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003805.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003805.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003805.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003805.step3.moto-purchase.json`
  - **TC-003806** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003806.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003806.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-003806.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003806.step3.totals.json`
  - **TC-003807** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003807.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003807.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003807.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003807.step3.totals.json`
  - **TC-003808** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003808.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003808.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003808.step2.totals.json`
  - **TC-003809** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003809.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003810** — BUYPASS ATL105 Valero Proprietary Mail/Phone Purchase – Manual / Keyed — TC-003810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003810.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003674** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003674.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003675** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003675.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003677** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003677.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003678** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003678.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003679** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003679.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003681** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003681.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003682** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003682.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003686** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003686.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003687** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003687.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003688** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003688.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003689** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003689.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003689.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003689.step2.reversal.json`
  - **TC-003690** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003690.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003690.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003690.step2.timeout-reversal.json`
  - **TC-003691** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003691.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003691.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003691.step2.void.json`
  - **TC-003692** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003692.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003692.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003692.step2.timeout-reversal.json`
  - **TC-003693** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003693.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003693.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003693.step2.split-tender.json`
  - **TC-003694** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003694.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003694.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003694.step2.timeout-reversal.json`
  - **TC-003695** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003695.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003695.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003695.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003695.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003695.step4.timeout-reversal.json`
  - **TC-003696** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003696.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003696.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003696.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003696.step3.totals.json`
  - **TC-003697** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003697.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003697.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003697.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003697.step3.totals.json`
  - **TC-003698** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003698.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003698.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003698.step2.totals.json`
  - **TC-003701** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003701.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003702** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003702.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003704** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-003704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003704.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003768** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003768.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003769** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003769.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003771** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003771.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003772** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003772.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003773** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003773.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003775** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003775.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003776** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003776.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003780** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003780.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003781** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003781.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003782** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003782.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003783** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003783.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003784** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003784.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003784.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003784.step2.reversal.json`
  - **TC-003785** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003785.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003785.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003785.step2.timeout-reversal.json`
  - **TC-003786** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003786.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003786.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003786.step2.void.json`
  - **TC-003787** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003787.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003787.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003787.step2.timeout-reversal.json`
  - **TC-003788** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003788.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003788.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003788.step2.split-tender.json`
  - **TC-003789** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003789.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003789.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003789.step2.timeout-reversal.json`
  - **TC-003790** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003790.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003790.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003790.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003790.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003790.step4.timeout-reversal.json`
  - **TC-003791** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003791.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003791.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003791.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003791.step3.totals.json`
  - **TC-003792** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003792.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003792.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003792.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003792.step3.totals.json`
  - **TC-003793** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003793.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003793.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003793.step2.totals.json`
  - **TC-003796** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003796.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003797** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003797.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003799** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-003799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003799.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003573** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003573.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003574** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003574.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003576** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003576.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003577** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003577.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003578** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003578.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003580** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003580.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003581** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003581.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003585** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003585.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003586** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003586.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003587** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003587.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003588** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003588.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003590** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003590.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003590.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003590.step2.reversal.json`
  - **TC-003591** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003591.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003591.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003591.step2.timeout-reversal.json`
  - **TC-003592** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003592.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003592.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003592.step2.void.json`
  - **TC-003593** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003593.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003593.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003593.step2.timeout-reversal.json`
  - **TC-003594** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003594.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003594.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003594.step2.split-tender.json`
  - **TC-003595** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003595.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003595.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003595.step2.timeout-reversal.json`
  - **TC-003596** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003596.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003596.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003596.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003596.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003596.step4.timeout-reversal.json`
  - **TC-003597** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003597.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003597.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003597.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003597.step3.totals.json`
  - **TC-003598** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003598.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003598.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003598.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003598.step3.totals.json`
  - **TC-003599** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003599.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003599.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003599.step2.totals.json`
  - **TC-003603** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003603.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003605** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003605.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003978** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003978.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003980** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip — TC-003980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003980.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003606** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003606.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003607** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003607.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003609** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003609.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003610** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003610.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003611** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003611.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003613** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003613.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003614** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003614.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003618** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003618.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003619** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003619.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003620** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003620.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003622** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003622.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003622.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003622.step2.reversal.json`
  - **TC-003623** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003623.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003623.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003623.step2.timeout-reversal.json`
  - **TC-003624** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003624.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003624.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003624.step2.void.json`
  - **TC-003625** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003625.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003625.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003625.step2.timeout-reversal.json`
  - **TC-003626** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003626.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003626.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003626.step2.split-tender.json`
  - **TC-003627** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003627.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003627.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003627.step2.timeout-reversal.json`
  - **TC-003628** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003628.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003628.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003628.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003628.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003628.step4.timeout-reversal.json`
  - **TC-003629** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003629.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003629.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003629.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003629.step3.totals.json`
  - **TC-003630** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003630.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003630.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003630.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003630.step3.totals.json`
  - **TC-003631** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003631.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003631.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003631.step2.totals.json`
  - **TC-003635** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003635.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003637** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003637.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003977** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip — TC-003977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003977.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003737** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003737.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003738** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003738.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003740** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003740.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003741** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003741.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003742** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003742.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003744** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003744.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003745** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003745.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003749** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003749.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003750** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003750.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003751** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003751.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003752** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003752.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003752.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003752.step2.reversal.json`
  - **TC-003753** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003753.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003753.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003753.step2.timeout-reversal.json`
  - **TC-003754** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003754.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003754.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003754.step2.void.json`
  - **TC-003755** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003755.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003755.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003755.step2.timeout-reversal.json`
  - **TC-003756** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003756.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003756.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003756.step2.split-tender.json`
  - **TC-003757** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003757.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003757.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003757.step2.timeout-reversal.json`
  - **TC-003758** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003758.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003758.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003758.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003758.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003758.step4.timeout-reversal.json`
  - **TC-003759** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003759.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003759.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003759.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003759.step3.totals.json`
  - **TC-003760** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003760.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003760.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003760.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003760.step3.totals.json`
  - **TC-003761** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003761.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003761.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003761.step2.totals.json`
  - **TC-003764** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003764.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003765** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003765.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003767** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback — TC-003767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003767.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003638** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003638.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003639** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003639.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003641** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003641.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003642** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003642.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003643** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003643.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003645** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003645.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003646** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003646.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003650** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003650.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003651** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003651.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003652** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003652.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003653** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003653.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003654** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003654.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003655** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003655.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003656** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003656.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003656.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003656.step2.reversal.json`
  - **TC-003657** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003657.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003657.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003657.step2.timeout-reversal.json`
  - **TC-003658** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003658.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003658.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003658.step2.void.json`
  - **TC-003659** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003659.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003659.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003659.step2.timeout-reversal.json`
  - **TC-003660** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003660.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003660.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003660.step2.split-tender.json`
  - **TC-003661** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003661.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003661.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003661.step2.timeout-reversal.json`
  - **TC-003662** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003662.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003662.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003662.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003662.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003662.step4.timeout-reversal.json`
  - **TC-003663** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003663.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003663.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003663.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003663.step3.totals.json`
  - **TC-003664** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003664.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003664.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003664.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003664.step3.totals.json`
  - **TC-003665** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003665.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003665.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003665.step2.totals.json`
  - **TC-003669** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003669.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003671** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003671.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003672** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003672.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003673** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe — TC-003673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003673.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003705** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003705.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003706** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003706.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003708** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003708.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003709** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003709.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003710** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003710.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003712** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003712.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003713** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003713.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003717** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003717.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003718** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003718.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003719** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003719.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003720** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003720.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003721** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003721.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003721.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003721.step2.reversal.json`
  - **TC-003722** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003722.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003722.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003722.step2.timeout-reversal.json`
  - **TC-003723** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003723.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003723.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003723.step2.void.json`
  - **TC-003724** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003724.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003724.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003724.step2.timeout-reversal.json`
  - **TC-003725** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003725.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003725.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003725.step2.split-tender.json`
  - **TC-003726** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003726.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003726.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003726.step2.timeout-reversal.json`
  - **TC-003727** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003727.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003727.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003727.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003727.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003727.step4.timeout-reversal.json`
  - **TC-003728** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003728.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003728.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003728.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003728.step3.totals.json`
  - **TC-003729** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003729.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003729.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003729.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003729.step3.totals.json`
  - **TC-003730** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003730.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003730.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003730.step2.totals.json`
  - **TC-003733** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003733.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003734** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003734.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003736** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed — TC-003736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003736.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003928** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-003928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003928.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003929** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-003929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003929.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003930** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-003930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003930.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003930.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003930.step2.void-return.json`
  - **TC-003931** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-003931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003931.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003931.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003931.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003931.step3.totals.json`
  - **TC-003932** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-003932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003932.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003932.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003932.step2.totals.json`
  - **TC-003933** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-003933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003933.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003946** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-003946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003946.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003947** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-003947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003947.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003948** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-003948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003948.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003948.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003948.step2.void-return.json`
  - **TC-003949** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-003949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003949.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003949.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003949.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003949.step3.totals.json`
  - **TC-003950** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-003950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003950.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003950.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003950.step2.totals.json`
  - **TC-003951** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-003951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003951.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003908** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003908.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003909** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003909.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003910** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003910.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003910.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003910.step2.void-return.json`
  - **TC-003911** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003911.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003911.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003911.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003911.step3.totals.json`
  - **TC-003912** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003912.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003912.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003912.step2.totals.json`
  - **TC-003913** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003913.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003975** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003975.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-003976** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003976.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-003979** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip — TC-003979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003979.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003915** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip — TC-003915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003915.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003916** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip — TC-003916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003916.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003917** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip — TC-003917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003917.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003917.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003917.step2.void-return.json`
  - **TC-003918** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip — TC-003918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003918.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003918.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003918.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003918.step3.totals.json`
  - **TC-003919** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip — TC-003919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003919.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003919.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003919.step2.totals.json`
  - **TC-003920** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip — TC-003920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003920.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003940** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback — TC-003940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003940.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003941** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback — TC-003941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003941.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003942** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback — TC-003942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003942.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003942.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003942.step2.void-return.json`
  - **TC-003943** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback — TC-003943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003943.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003943.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003943.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003943.step3.totals.json`
  - **TC-003944** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback — TC-003944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003944.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003944.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003944.step2.totals.json`
  - **TC-003945** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback — TC-003945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003945.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003922** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe — TC-003922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003922.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003923** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe — TC-003923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003923.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-003924** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe — TC-003924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003924.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003924.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003924.step2.void-return.json`
  - **TC-003925** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe — TC-003925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003925.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003925.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003925.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003925.step3.totals.json`
  - **TC-003926** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe — TC-003926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003926.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003926.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003926.step2.totals.json`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003934** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed — TC-003934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003934.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003935** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed — TC-003935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003935.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7055` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-003936** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed — TC-003936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003936.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003936.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003936.step2.void-return.json`
  - **TC-003937** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed — TC-003937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003937.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003937.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003937.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003937.step3.totals.json`
  - **TC-003938** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed — TC-003938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003938.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003938.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003938.step2.totals.json`
  - **TC-003939** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed — TC-003939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003939.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7050` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-VALERO-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Valero Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
