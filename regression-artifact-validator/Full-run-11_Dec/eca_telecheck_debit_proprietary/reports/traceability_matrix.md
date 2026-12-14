# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-8856e103a6` · Filter `full-atl105` · Selection `{"network": ["ECA_TELECHECK_DEBIT"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:03:49.160130+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:03:52.603802+00:00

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
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011895 |  | PASS | test_data/TD-TC-011895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011896 |  | PASS | test_data/TD-TC-011896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011897 |  | PASS | step 1: test_data/TD-TC-011897.step1.account-verification.json; step 2: test_data/TD-TC-011897.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011898 |  | PASS | test_data/TD-TC-011898.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011907 |  | PASS | test_data/TD-TC-011907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011908 |  | PASS | test_data/TD-TC-011908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011909 |  | PASS | step 1: test_data/TD-TC-011909.step1.account-verification.json; step 2: test_data/TD-TC-011909.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011910 |  | PASS | test_data/TD-TC-011910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011903 |  | PASS | test_data/TD-TC-011903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011904 |  | PASS | test_data/TD-TC-011904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011905 |  | PASS | step 1: test_data/TD-TC-011905.step1.account-verification.json; step 2: test_data/TD-TC-011905.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011906 |  | PASS | test_data/TD-TC-011906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011889 |  | PASS | test_data/TD-TC-011889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011890 |  | PASS | test_data/TD-TC-011890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011891 |  | PASS | step 1: test_data/TD-TC-011891.step1.account-verification.json; step 2: test_data/TD-TC-011891.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011892 |  | PASS | test_data/TD-TC-011892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011893 |  | PASS | test_data/TD-TC-011893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011894 |  | PASS | test_data/TD-TC-011894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011899 |  | PASS | test_data/TD-TC-011899.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011900 |  | PASS | test_data/TD-TC-011900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011901 |  | PASS | step 1: test_data/TD-TC-011901.step1.account-verification.json; step 2: test_data/TD-TC-011901.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011902 |  | PASS | test_data/TD-TC-011902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011787 |  | PASS | test_data/TD-TC-011787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011788 |  | PASS | test_data/TD-TC-011788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011789 |  | PASS | step 1: test_data/TD-TC-011789.step1.auth-only.json; step 2: test_data/TD-TC-011789.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011790 |  | PASS | step 1: test_data/TD-TC-011790.step1.auth-only.json; step 2: test_data/TD-TC-011790.step2.completion.json; step 3: test_data/TD-TC-011790.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011791 |  | PASS | step 1: test_data/TD-TC-011791.step1.auth-only.json; step 2: test_data/TD-TC-011791.step2.completion.json; step 3: test_data/TD-TC-011791.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011792 |  | PASS | step 1: test_data/TD-TC-011792.step1.auth-only.json; step 2: test_data/TD-TC-011792.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011793 |  | PASS | step 1: test_data/TD-TC-011793.step1.auth-only.json; step 2: test_data/TD-TC-011793.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011794 |  | PASS | step 1: test_data/TD-TC-011794.step1.auth-only.json; step 2: test_data/TD-TC-011794.step2.completion.json; step 3: test_data/TD-TC-011794.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011795 |  | PASS | step 1: test_data/TD-TC-011795.step1.auth-only.json; step 2: test_data/TD-TC-011795.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011796 |  | PASS | step 1: test_data/TD-TC-011796.step1.auth-only.json; step 2: test_data/TD-TC-011796.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011797 |  | PASS | test_data/TD-TC-011797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011820 |  | PASS | test_data/TD-TC-011820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011821 |  | PASS | test_data/TD-TC-011821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011822 |  | PASS | step 1: test_data/TD-TC-011822.step1.auth-only.json; step 2: test_data/TD-TC-011822.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011823 |  | PASS | step 1: test_data/TD-TC-011823.step1.auth-only.json; step 2: test_data/TD-TC-011823.step2.completion.json; step 3: test_data/TD-TC-011823.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011824 |  | PASS | step 1: test_data/TD-TC-011824.step1.auth-only.json; step 2: test_data/TD-TC-011824.step2.completion.json; step 3: test_data/TD-TC-011824.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011825 |  | PASS | step 1: test_data/TD-TC-011825.step1.auth-only.json; step 2: test_data/TD-TC-011825.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011826 |  | PASS | step 1: test_data/TD-TC-011826.step1.auth-only.json; step 2: test_data/TD-TC-011826.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011827 |  | PASS | step 1: test_data/TD-TC-011827.step1.auth-only.json; step 2: test_data/TD-TC-011827.step2.completion.json; step 3: test_data/TD-TC-011827.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011828 |  | PASS | step 1: test_data/TD-TC-011828.step1.auth-only.json; step 2: test_data/TD-TC-011828.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011829 |  | PASS | step 1: test_data/TD-TC-011829.step1.auth-only.json; step 2: test_data/TD-TC-011829.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011830 |  | PASS | test_data/TD-TC-011830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011748 |  | PASS | test_data/TD-TC-011748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011749 |  | PASS | test_data/TD-TC-011749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011750 |  | PASS | step 1: test_data/TD-TC-011750.step1.auth-only.json; step 2: test_data/TD-TC-011750.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011751 |  | PASS | step 1: test_data/TD-TC-011751.step1.auth-only.json; step 2: test_data/TD-TC-011751.step2.completion.json; step 3: test_data/TD-TC-011751.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011752 |  | PASS | step 1: test_data/TD-TC-011752.step1.auth-only.json; step 2: test_data/TD-TC-011752.step2.completion.json; step 3: test_data/TD-TC-011752.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011753 |  | PASS | step 1: test_data/TD-TC-011753.step1.auth-only.json; step 2: test_data/TD-TC-011753.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011754 |  | PASS | step 1: test_data/TD-TC-011754.step1.auth-only.json; step 2: test_data/TD-TC-011754.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011755 |  | PASS | step 1: test_data/TD-TC-011755.step1.auth-only.json; step 2: test_data/TD-TC-011755.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011756 |  | PASS | step 1: test_data/TD-TC-011756.step1.auth-only.json; step 2: test_data/TD-TC-011756.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011757 |  | PASS | step 1: test_data/TD-TC-011757.step1.auth-only.json; step 2: test_data/TD-TC-011757.step2.completion.json; step 3: test_data/TD-TC-011757.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011758 |  | PASS | step 1: test_data/TD-TC-011758.step1.auth-only.json; step 2: test_data/TD-TC-011758.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011759 |  | PASS | test_data/TD-TC-011759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011760 |  | PASS | step 1: test_data/TD-TC-011760.step1.auth-only.json; step 2: test_data/TD-TC-011760.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011762 |  | PASS | test_data/TD-TC-011762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011763 |  | PASS | test_data/TD-TC-011763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011764 |  | PASS | step 1: test_data/TD-TC-011764.step1.auth-only.json; step 2: test_data/TD-TC-011764.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011765 |  | PASS | step 1: test_data/TD-TC-011765.step1.auth-only.json; step 2: test_data/TD-TC-011765.step2.completion.json; step 3: test_data/TD-TC-011765.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011766 |  | PASS | step 1: test_data/TD-TC-011766.step1.auth-only.json; step 2: test_data/TD-TC-011766.step2.completion.json; step 3: test_data/TD-TC-011766.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011767 |  | PASS | step 1: test_data/TD-TC-011767.step1.auth-only.json; step 2: test_data/TD-TC-011767.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011768 |  | PASS | step 1: test_data/TD-TC-011768.step1.auth-only.json; step 2: test_data/TD-TC-011768.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011769 |  | PASS | step 1: test_data/TD-TC-011769.step1.auth-only.json; step 2: test_data/TD-TC-011769.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011770 |  | PASS | step 1: test_data/TD-TC-011770.step1.auth-only.json; step 2: test_data/TD-TC-011770.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011771 |  | PASS | step 1: test_data/TD-TC-011771.step1.auth-only.json; step 2: test_data/TD-TC-011771.step2.completion.json; step 3: test_data/TD-TC-011771.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011772 |  | PASS | step 1: test_data/TD-TC-011772.step1.auth-only.json; step 2: test_data/TD-TC-011772.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011773 |  | PASS | test_data/TD-TC-011773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011774 |  | PASS | step 1: test_data/TD-TC-011774.step1.auth-only.json; step 2: test_data/TD-TC-011774.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011809 |  | PASS | test_data/TD-TC-011809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011810 |  | PASS | test_data/TD-TC-011810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011811 |  | PASS | step 1: test_data/TD-TC-011811.step1.auth-only.json; step 2: test_data/TD-TC-011811.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011812 |  | PASS | step 1: test_data/TD-TC-011812.step1.auth-only.json; step 2: test_data/TD-TC-011812.step2.completion.json; step 3: test_data/TD-TC-011812.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011813 |  | PASS | step 1: test_data/TD-TC-011813.step1.auth-only.json; step 2: test_data/TD-TC-011813.step2.completion.json; step 3: test_data/TD-TC-011813.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011814 |  | PASS | step 1: test_data/TD-TC-011814.step1.auth-only.json; step 2: test_data/TD-TC-011814.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011815 |  | PASS | step 1: test_data/TD-TC-011815.step1.auth-only.json; step 2: test_data/TD-TC-011815.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011816 |  | PASS | step 1: test_data/TD-TC-011816.step1.auth-only.json; step 2: test_data/TD-TC-011816.step2.completion.json; step 3: test_data/TD-TC-011816.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011817 |  | PASS | step 1: test_data/TD-TC-011817.step1.auth-only.json; step 2: test_data/TD-TC-011817.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011818 |  | PASS | step 1: test_data/TD-TC-011818.step1.auth-only.json; step 2: test_data/TD-TC-011818.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011819 |  | PASS | test_data/TD-TC-011819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011776 |  | PASS | test_data/TD-TC-011776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011777 |  | PASS | test_data/TD-TC-011777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011778 |  | PASS | step 1: test_data/TD-TC-011778.step1.auth-only.json; step 2: test_data/TD-TC-011778.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011779 |  | PASS | step 1: test_data/TD-TC-011779.step1.auth-only.json; step 2: test_data/TD-TC-011779.step2.completion.json; step 3: test_data/TD-TC-011779.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011780 |  | PASS | step 1: test_data/TD-TC-011780.step1.auth-only.json; step 2: test_data/TD-TC-011780.step2.completion.json; step 3: test_data/TD-TC-011780.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011781 |  | PASS | step 1: test_data/TD-TC-011781.step1.auth-only.json; step 2: test_data/TD-TC-011781.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011782 |  | PASS | step 1: test_data/TD-TC-011782.step1.auth-only.json; step 2: test_data/TD-TC-011782.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011783 |  | PASS | step 1: test_data/TD-TC-011783.step1.auth-only.json; step 2: test_data/TD-TC-011783.step2.completion.json; step 3: test_data/TD-TC-011783.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011784 |  | PASS | step 1: test_data/TD-TC-011784.step1.auth-only.json; step 2: test_data/TD-TC-011784.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011785 |  | PASS | step 1: test_data/TD-TC-011785.step1.auth-only.json; step 2: test_data/TD-TC-011785.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011798 |  | PASS | test_data/TD-TC-011798.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011799 |  | PASS | test_data/TD-TC-011799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011800 |  | PASS | step 1: test_data/TD-TC-011800.step1.auth-only.json; step 2: test_data/TD-TC-011800.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011801 |  | PASS | step 1: test_data/TD-TC-011801.step1.auth-only.json; step 2: test_data/TD-TC-011801.step2.completion.json; step 3: test_data/TD-TC-011801.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011802 |  | PASS | step 1: test_data/TD-TC-011802.step1.auth-only.json; step 2: test_data/TD-TC-011802.step2.completion.json; step 3: test_data/TD-TC-011802.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011803 |  | PASS | step 1: test_data/TD-TC-011803.step1.auth-only.json; step 2: test_data/TD-TC-011803.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011804 |  | PASS | step 1: test_data/TD-TC-011804.step1.auth-only.json; step 2: test_data/TD-TC-011804.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011805 |  | PASS | step 1: test_data/TD-TC-011805.step1.auth-only.json; step 2: test_data/TD-TC-011805.step2.completion.json; step 3: test_data/TD-TC-011805.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011806 |  | PASS | step 1: test_data/TD-TC-011806.step1.auth-only.json; step 2: test_data/TD-TC-011806.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011807 |  | PASS | step 1: test_data/TD-TC-011807.step1.auth-only.json; step 2: test_data/TD-TC-011807.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL | business_scenario | request | TC-011808 |  | PASS | test_data/TD-TC-011808.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011831 |  | PASS | test_data/TD-TC-011831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011832 |  | PASS | test_data/TD-TC-011832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011833 |  | PASS | step 1: test_data/TD-TC-011833.step1.moto-auth-only.json; step 2: test_data/TD-TC-011833.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011834 |  | PASS | step 1: test_data/TD-TC-011834.step1.moto-auth-only.json; step 2: test_data/TD-TC-011834.step2.completion.json; step 3: test_data/TD-TC-011834.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011835 |  | PASS | step 1: test_data/TD-TC-011835.step1.moto-auth-only.json; step 2: test_data/TD-TC-011835.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011836 |  | PASS | step 1: test_data/TD-TC-011836.step1.moto-auth-only.json; step 2: test_data/TD-TC-011836.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011837 |  | PASS | test_data/TD-TC-011837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011838 |  | PASS | test_data/TD-TC-011838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011839 |  | PASS | test_data/TD-TC-011839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011840 |  | PASS | test_data/TD-TC-011840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011841 |  | PASS | test_data/TD-TC-011841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011842 |  | PASS | test_data/TD-TC-011842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011843 |  | PASS | test_data/TD-TC-011843.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011844 |  | PASS | test_data/TD-TC-011844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011737 |  | PASS | test_data/TD-TC-011737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011738 |  | PASS | test_data/TD-TC-011738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011739 |  | PASS | step 1: test_data/TD-TC-011739.step1.moto-purchase.json; step 2: test_data/TD-TC-011739.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011740 |  | PASS | step 1: test_data/TD-TC-011740.step1.moto-purchase.json; step 2: test_data/TD-TC-011740.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011741 |  | PASS | step 1: test_data/TD-TC-011741.step1.moto-purchase.json; step 2: test_data/TD-TC-011741.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011742 |  | PASS | step 1: test_data/TD-TC-011742.step1.moto-purchase.json; step 2: test_data/TD-TC-011742.step2.timeout-reversal.json; step 3: test_data/TD-TC-011742.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011743 |  | PASS | step 1: test_data/TD-TC-011743.step1.moto-purchase.json; step 2: test_data/TD-TC-011743.step2.moto-reversal.json; step 3: test_data/TD-TC-011743.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011744 |  | PASS | step 1: test_data/TD-TC-011744.step1.moto-purchase.json; step 2: test_data/TD-TC-011744.step2.timeout-reversal.json; step 3: test_data/TD-TC-011744.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011745 |  | PASS | step 1: test_data/TD-TC-011745.step1.moto-purchase.json; step 2: test_data/TD-TC-011745.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011746 |  | PASS | test_data/TD-TC-011746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011747 |  | PASS | test_data/TD-TC-011747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011611 |  | PASS | test_data/TD-TC-011611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011612 |  | PASS | test_data/TD-TC-011612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011614 |  | PASS | test_data/TD-TC-011614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011615 |  | PASS | test_data/TD-TC-011615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011616 |  | PASS | test_data/TD-TC-011616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011618 |  | PASS | test_data/TD-TC-011618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011619 |  | PASS | test_data/TD-TC-011619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011623 |  | PASS | test_data/TD-TC-011623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011624 |  | PASS | test_data/TD-TC-011624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011625 |  | PASS | test_data/TD-TC-011625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011626 |  | PASS | step 1: test_data/TD-TC-011626.step1.purchase.json; step 2: test_data/TD-TC-011626.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011627 |  | PASS | step 1: test_data/TD-TC-011627.step1.purchase.json; step 2: test_data/TD-TC-011627.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011628 |  | PASS | step 1: test_data/TD-TC-011628.step1.purchase.json; step 2: test_data/TD-TC-011628.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011629 |  | PASS | step 1: test_data/TD-TC-011629.step1.purchase.json; step 2: test_data/TD-TC-011629.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011630 |  | PASS | step 1: test_data/TD-TC-011630.step1.purchase.json; step 2: test_data/TD-TC-011630.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011631 |  | PASS | step 1: test_data/TD-TC-011631.step1.purchase.json; step 2: test_data/TD-TC-011631.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011632 |  | PASS | step 1: test_data/TD-TC-011632.step1.purchase.json; step 2: test_data/TD-TC-011632.step2.timeout-reversal.json; step 3: test_data/TD-TC-011632.step3.timeout-reversal.json; step 4: test_data/TD-TC-011632.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011633 |  | PASS | step 1: test_data/TD-TC-011633.step1.purchase.json; step 2: test_data/TD-TC-011633.step2.reversal.json; step 3: test_data/TD-TC-011633.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011634 |  | PASS | step 1: test_data/TD-TC-011634.step1.purchase.json; step 2: test_data/TD-TC-011634.step2.timeout-reversal.json; step 3: test_data/TD-TC-011634.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011635 |  | PASS | step 1: test_data/TD-TC-011635.step1.purchase.json; step 2: test_data/TD-TC-011635.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011638 |  | PASS | test_data/TD-TC-011638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011639 |  | PASS | test_data/TD-TC-011639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011641 |  | PASS | test_data/TD-TC-011641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011705 |  | PASS | test_data/TD-TC-011705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011706 |  | PASS | test_data/TD-TC-011706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011708 |  | PASS | test_data/TD-TC-011708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011709 |  | PASS | test_data/TD-TC-011709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011710 |  | PASS | test_data/TD-TC-011710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011712 |  | PASS | test_data/TD-TC-011712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011713 |  | PASS | test_data/TD-TC-011713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011717 |  | PASS | test_data/TD-TC-011717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011718 |  | PASS | test_data/TD-TC-011718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011719 |  | PASS | test_data/TD-TC-011719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011720 |  | PASS | test_data/TD-TC-011720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011721 |  | PASS | step 1: test_data/TD-TC-011721.step1.purchase.json; step 2: test_data/TD-TC-011721.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011722 |  | PASS | step 1: test_data/TD-TC-011722.step1.purchase.json; step 2: test_data/TD-TC-011722.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011723 |  | PASS | step 1: test_data/TD-TC-011723.step1.purchase.json; step 2: test_data/TD-TC-011723.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011724 |  | PASS | step 1: test_data/TD-TC-011724.step1.purchase.json; step 2: test_data/TD-TC-011724.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011725 |  | PASS | step 1: test_data/TD-TC-011725.step1.purchase.json; step 2: test_data/TD-TC-011725.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011726 |  | PASS | step 1: test_data/TD-TC-011726.step1.purchase.json; step 2: test_data/TD-TC-011726.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011727 |  | PASS | step 1: test_data/TD-TC-011727.step1.purchase.json; step 2: test_data/TD-TC-011727.step2.timeout-reversal.json; step 3: test_data/TD-TC-011727.step3.timeout-reversal.json; step 4: test_data/TD-TC-011727.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011728 |  | PASS | step 1: test_data/TD-TC-011728.step1.purchase.json; step 2: test_data/TD-TC-011728.step2.reversal.json; step 3: test_data/TD-TC-011728.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011729 |  | PASS | step 1: test_data/TD-TC-011729.step1.purchase.json; step 2: test_data/TD-TC-011729.step2.timeout-reversal.json; step 3: test_data/TD-TC-011729.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011730 |  | PASS | step 1: test_data/TD-TC-011730.step1.purchase.json; step 2: test_data/TD-TC-011730.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011733 |  | PASS | test_data/TD-TC-011733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011734 |  | PASS | test_data/TD-TC-011734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011736 |  | PASS | test_data/TD-TC-011736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011510 |  | PASS | test_data/TD-TC-011510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011511 |  | PASS | test_data/TD-TC-011511.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011513 |  | PASS | test_data/TD-TC-011513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011514 |  | PASS | test_data/TD-TC-011514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011515 |  | PASS | test_data/TD-TC-011515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011517 |  | PASS | test_data/TD-TC-011517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011518 |  | PASS | test_data/TD-TC-011518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011522 |  | PASS | test_data/TD-TC-011522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011523 |  | PASS | test_data/TD-TC-011523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011524 |  | PASS | test_data/TD-TC-011524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011525 |  | PASS | test_data/TD-TC-011525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011527 |  | PASS | step 1: test_data/TD-TC-011527.step1.purchase.json; step 2: test_data/TD-TC-011527.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011528 |  | PASS | step 1: test_data/TD-TC-011528.step1.purchase.json; step 2: test_data/TD-TC-011528.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011529 |  | PASS | step 1: test_data/TD-TC-011529.step1.purchase.json; step 2: test_data/TD-TC-011529.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011530 |  | PASS | step 1: test_data/TD-TC-011530.step1.purchase.json; step 2: test_data/TD-TC-011530.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011531 |  | PASS | step 1: test_data/TD-TC-011531.step1.purchase.json; step 2: test_data/TD-TC-011531.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011532 |  | PASS | step 1: test_data/TD-TC-011532.step1.purchase.json; step 2: test_data/TD-TC-011532.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011533 |  | PASS | step 1: test_data/TD-TC-011533.step1.purchase.json; step 2: test_data/TD-TC-011533.step2.timeout-reversal.json; step 3: test_data/TD-TC-011533.step3.timeout-reversal.json; step 4: test_data/TD-TC-011533.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011534 |  | PASS | step 1: test_data/TD-TC-011534.step1.purchase.json; step 2: test_data/TD-TC-011534.step2.reversal.json; step 3: test_data/TD-TC-011534.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011535 |  | PASS | step 1: test_data/TD-TC-011535.step1.purchase.json; step 2: test_data/TD-TC-011535.step2.timeout-reversal.json; step 3: test_data/TD-TC-011535.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011536 |  | PASS | step 1: test_data/TD-TC-011536.step1.purchase.json; step 2: test_data/TD-TC-011536.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011540 |  | PASS | test_data/TD-TC-011540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011542 |  | PASS | test_data/TD-TC-011542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011915 |  | PASS | test_data/TD-TC-011915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-011917 |  | PASS | test_data/TD-TC-011917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011543 |  | PASS | test_data/TD-TC-011543.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011544 |  | PASS | test_data/TD-TC-011544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011546 |  | PASS | test_data/TD-TC-011546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011547 |  | PASS | test_data/TD-TC-011547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011548 |  | PASS | test_data/TD-TC-011548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011550 |  | PASS | test_data/TD-TC-011550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011551 |  | PASS | test_data/TD-TC-011551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011555 |  | PASS | test_data/TD-TC-011555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011556 |  | PASS | test_data/TD-TC-011556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011557 |  | PASS | test_data/TD-TC-011557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011559 |  | PASS | step 1: test_data/TD-TC-011559.step1.purchase.json; step 2: test_data/TD-TC-011559.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011560 |  | PASS | step 1: test_data/TD-TC-011560.step1.purchase.json; step 2: test_data/TD-TC-011560.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011561 |  | PASS | step 1: test_data/TD-TC-011561.step1.purchase.json; step 2: test_data/TD-TC-011561.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011562 |  | PASS | step 1: test_data/TD-TC-011562.step1.purchase.json; step 2: test_data/TD-TC-011562.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011563 |  | PASS | step 1: test_data/TD-TC-011563.step1.purchase.json; step 2: test_data/TD-TC-011563.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011564 |  | PASS | step 1: test_data/TD-TC-011564.step1.purchase.json; step 2: test_data/TD-TC-011564.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011565 |  | PASS | step 1: test_data/TD-TC-011565.step1.purchase.json; step 2: test_data/TD-TC-011565.step2.timeout-reversal.json; step 3: test_data/TD-TC-011565.step3.timeout-reversal.json; step 4: test_data/TD-TC-011565.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011566 |  | PASS | step 1: test_data/TD-TC-011566.step1.purchase.json; step 2: test_data/TD-TC-011566.step2.reversal.json; step 3: test_data/TD-TC-011566.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011567 |  | PASS | step 1: test_data/TD-TC-011567.step1.purchase.json; step 2: test_data/TD-TC-011567.step2.timeout-reversal.json; step 3: test_data/TD-TC-011567.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011568 |  | PASS | step 1: test_data/TD-TC-011568.step1.purchase.json; step 2: test_data/TD-TC-011568.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011572 |  | PASS | test_data/TD-TC-011572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011574 |  | PASS | test_data/TD-TC-011574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011914 |  | PASS | test_data/TD-TC-011914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011674 |  | PASS | test_data/TD-TC-011674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011675 |  | PASS | test_data/TD-TC-011675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011677 |  | PASS | test_data/TD-TC-011677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011678 |  | PASS | test_data/TD-TC-011678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011679 |  | PASS | test_data/TD-TC-011679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011681 |  | PASS | test_data/TD-TC-011681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011682 |  | PASS | test_data/TD-TC-011682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011686 |  | PASS | test_data/TD-TC-011686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011687 |  | PASS | test_data/TD-TC-011687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011688 |  | PASS | test_data/TD-TC-011688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011689 |  | PASS | step 1: test_data/TD-TC-011689.step1.purchase.json; step 2: test_data/TD-TC-011689.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011690 |  | PASS | step 1: test_data/TD-TC-011690.step1.purchase.json; step 2: test_data/TD-TC-011690.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011691 |  | PASS | step 1: test_data/TD-TC-011691.step1.purchase.json; step 2: test_data/TD-TC-011691.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011692 |  | PASS | step 1: test_data/TD-TC-011692.step1.purchase.json; step 2: test_data/TD-TC-011692.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011693 |  | PASS | step 1: test_data/TD-TC-011693.step1.purchase.json; step 2: test_data/TD-TC-011693.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011694 |  | PASS | step 1: test_data/TD-TC-011694.step1.purchase.json; step 2: test_data/TD-TC-011694.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011695 |  | PASS | step 1: test_data/TD-TC-011695.step1.purchase.json; step 2: test_data/TD-TC-011695.step2.timeout-reversal.json; step 3: test_data/TD-TC-011695.step3.timeout-reversal.json; step 4: test_data/TD-TC-011695.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011696 |  | PASS | step 1: test_data/TD-TC-011696.step1.purchase.json; step 2: test_data/TD-TC-011696.step2.reversal.json; step 3: test_data/TD-TC-011696.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011697 |  | PASS | step 1: test_data/TD-TC-011697.step1.purchase.json; step 2: test_data/TD-TC-011697.step2.timeout-reversal.json; step 3: test_data/TD-TC-011697.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011698 |  | PASS | step 1: test_data/TD-TC-011698.step1.purchase.json; step 2: test_data/TD-TC-011698.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011701 |  | PASS | test_data/TD-TC-011701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011702 |  | PASS | test_data/TD-TC-011702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011704 |  | PASS | test_data/TD-TC-011704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011575 |  | PASS | test_data/TD-TC-011575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011576 |  | PASS | test_data/TD-TC-011576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011578 |  | PASS | test_data/TD-TC-011578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011579 |  | PASS | test_data/TD-TC-011579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011580 |  | PASS | test_data/TD-TC-011580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011582 |  | PASS | test_data/TD-TC-011582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011583 |  | PASS | test_data/TD-TC-011583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011587 |  | PASS | test_data/TD-TC-011587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011588 |  | PASS | test_data/TD-TC-011588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011589 |  | PASS | test_data/TD-TC-011589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011590 |  | PASS | test_data/TD-TC-011590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011591 |  | PASS | test_data/TD-TC-011591.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011592 |  | PASS | test_data/TD-TC-011592.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011593 |  | PASS | step 1: test_data/TD-TC-011593.step1.purchase.json; step 2: test_data/TD-TC-011593.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011594 |  | PASS | step 1: test_data/TD-TC-011594.step1.purchase.json; step 2: test_data/TD-TC-011594.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011595 |  | PASS | step 1: test_data/TD-TC-011595.step1.purchase.json; step 2: test_data/TD-TC-011595.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011596 |  | PASS | step 1: test_data/TD-TC-011596.step1.purchase.json; step 2: test_data/TD-TC-011596.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011597 |  | PASS | step 1: test_data/TD-TC-011597.step1.purchase.json; step 2: test_data/TD-TC-011597.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011598 |  | PASS | step 1: test_data/TD-TC-011598.step1.purchase.json; step 2: test_data/TD-TC-011598.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011599 |  | PASS | step 1: test_data/TD-TC-011599.step1.purchase.json; step 2: test_data/TD-TC-011599.step2.timeout-reversal.json; step 3: test_data/TD-TC-011599.step3.timeout-reversal.json; step 4: test_data/TD-TC-011599.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011600 |  | PASS | step 1: test_data/TD-TC-011600.step1.purchase.json; step 2: test_data/TD-TC-011600.step2.reversal.json; step 3: test_data/TD-TC-011600.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011601 |  | PASS | step 1: test_data/TD-TC-011601.step1.purchase.json; step 2: test_data/TD-TC-011601.step2.timeout-reversal.json; step 3: test_data/TD-TC-011601.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011602 |  | PASS | step 1: test_data/TD-TC-011602.step1.purchase.json; step 2: test_data/TD-TC-011602.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011606 |  | PASS | test_data/TD-TC-011606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011608 |  | PASS | test_data/TD-TC-011608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011609 |  | PASS | test_data/TD-TC-011609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011610 |  | PASS | test_data/TD-TC-011610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011642 |  | PASS | test_data/TD-TC-011642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011643 |  | PASS | test_data/TD-TC-011643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011645 |  | PASS | test_data/TD-TC-011645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011646 |  | PASS | test_data/TD-TC-011646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011647 |  | PASS | test_data/TD-TC-011647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011649 |  | PASS | test_data/TD-TC-011649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011650 |  | PASS | test_data/TD-TC-011650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011654 |  | PASS | test_data/TD-TC-011654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011655 |  | PASS | test_data/TD-TC-011655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011656 |  | PASS | test_data/TD-TC-011656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011657 |  | PASS | test_data/TD-TC-011657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011658 |  | PASS | step 1: test_data/TD-TC-011658.step1.purchase.json; step 2: test_data/TD-TC-011658.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011659 |  | PASS | step 1: test_data/TD-TC-011659.step1.purchase.json; step 2: test_data/TD-TC-011659.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011660 |  | PASS | step 1: test_data/TD-TC-011660.step1.purchase.json; step 2: test_data/TD-TC-011660.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011661 |  | PASS | step 1: test_data/TD-TC-011661.step1.purchase.json; step 2: test_data/TD-TC-011661.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011662 |  | PASS | step 1: test_data/TD-TC-011662.step1.purchase.json; step 2: test_data/TD-TC-011662.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011663 |  | PASS | step 1: test_data/TD-TC-011663.step1.purchase.json; step 2: test_data/TD-TC-011663.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011664 |  | PASS | step 1: test_data/TD-TC-011664.step1.purchase.json; step 2: test_data/TD-TC-011664.step2.timeout-reversal.json; step 3: test_data/TD-TC-011664.step3.timeout-reversal.json; step 4: test_data/TD-TC-011664.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011665 |  | PASS | step 1: test_data/TD-TC-011665.step1.purchase.json; step 2: test_data/TD-TC-011665.step2.reversal.json; step 3: test_data/TD-TC-011665.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011666 |  | PASS | step 1: test_data/TD-TC-011666.step1.purchase.json; step 2: test_data/TD-TC-011666.step2.timeout-reversal.json; step 3: test_data/TD-TC-011666.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011667 |  | PASS | step 1: test_data/TD-TC-011667.step1.purchase.json; step 2: test_data/TD-TC-011667.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011670 |  | PASS | test_data/TD-TC-011670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011671 |  | PASS | test_data/TD-TC-011671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL | business_scenario | request | TC-011673 |  | PASS | test_data/TD-TC-011673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011865 |  | PASS | test_data/TD-TC-011865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011866 |  | PASS | test_data/TD-TC-011866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011867 |  | PASS | step 1: test_data/TD-TC-011867.step1.return.json; step 2: test_data/TD-TC-011867.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011868 |  | PASS | step 1: test_data/TD-TC-011868.step1.return.json; step 2: test_data/TD-TC-011868.step2.void-return.json; step 3: test_data/TD-TC-011868.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011869 |  | PASS | step 1: test_data/TD-TC-011869.step1.return.json; step 2: test_data/TD-TC-011869.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011870 |  | PASS | test_data/TD-TC-011870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011883 |  | PASS | test_data/TD-TC-011883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011884 |  | PASS | test_data/TD-TC-011884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011885 |  | PASS | step 1: test_data/TD-TC-011885.step1.return.json; step 2: test_data/TD-TC-011885.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011886 |  | PASS | step 1: test_data/TD-TC-011886.step1.return.json; step 2: test_data/TD-TC-011886.step2.void-return.json; step 3: test_data/TD-TC-011886.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011887 |  | PASS | step 1: test_data/TD-TC-011887.step1.return.json; step 2: test_data/TD-TC-011887.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011888 |  | PASS | test_data/TD-TC-011888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011845 |  | PASS | test_data/TD-TC-011845.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011846 |  | PASS | test_data/TD-TC-011846.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011847 |  | PASS | step 1: test_data/TD-TC-011847.step1.return.json; step 2: test_data/TD-TC-011847.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011848 |  | PASS | step 1: test_data/TD-TC-011848.step1.return.json; step 2: test_data/TD-TC-011848.step2.void-return.json; step 3: test_data/TD-TC-011848.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011849 |  | PASS | step 1: test_data/TD-TC-011849.step1.return.json; step 2: test_data/TD-TC-011849.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011850 |  | PASS | test_data/TD-TC-011850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011912 |  | PASS | test_data/TD-TC-011912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011913 |  | PASS | test_data/TD-TC-011913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT | business_scenario | request | TC-011916 |  | PASS | test_data/TD-TC-011916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011852 |  | PASS | test_data/TD-TC-011852.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011853 |  | PASS | test_data/TD-TC-011853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011854 |  | PASS | step 1: test_data/TD-TC-011854.step1.return.json; step 2: test_data/TD-TC-011854.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011855 |  | PASS | step 1: test_data/TD-TC-011855.step1.return.json; step 2: test_data/TD-TC-011855.step2.void-return.json; step 3: test_data/TD-TC-011855.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011856 |  | PASS | step 1: test_data/TD-TC-011856.step1.return.json; step 2: test_data/TD-TC-011856.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011857 |  | PASS | test_data/TD-TC-011857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK | business_scenario | request | TC-011877 |  | PASS | test_data/TD-TC-011877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK | business_scenario | request | TC-011878 |  | PASS | test_data/TD-TC-011878.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK | business_scenario | request | TC-011879 |  | PASS | step 1: test_data/TD-TC-011879.step1.return.json; step 2: test_data/TD-TC-011879.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK | business_scenario | request | TC-011880 |  | PASS | step 1: test_data/TD-TC-011880.step1.return.json; step 2: test_data/TD-TC-011880.step2.void-return.json; step 3: test_data/TD-TC-011880.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK | business_scenario | request | TC-011881 |  | PASS | step 1: test_data/TD-TC-011881.step1.return.json; step 2: test_data/TD-TC-011881.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK | business_scenario | request | TC-011882 |  | PASS | test_data/TD-TC-011882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE | business_scenario | request | TC-011859 |  | PASS | test_data/TD-TC-011859.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE | business_scenario | request | TC-011860 |  | PASS | test_data/TD-TC-011860.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE | business_scenario | request | TC-011861 |  | PASS | step 1: test_data/TD-TC-011861.step1.return.json; step 2: test_data/TD-TC-011861.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE | business_scenario | request | TC-011862 |  | PASS | step 1: test_data/TD-TC-011862.step1.return.json; step 2: test_data/TD-TC-011862.step2.void-return.json; step 3: test_data/TD-TC-011862.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE | business_scenario | request | TC-011863 |  | PASS | step 1: test_data/TD-TC-011863.step1.return.json; step 2: test_data/TD-TC-011863.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL | business_scenario | request | TC-011871 |  | PASS | test_data/TD-TC-011871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL | business_scenario | request | TC-011872 |  | PASS | test_data/TD-TC-011872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL | business_scenario | request | TC-011873 |  | PASS | step 1: test_data/TD-TC-011873.step1.return.json; step 2: test_data/TD-TC-011873.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL | business_scenario | request | TC-011874 |  | PASS | step 1: test_data/TD-TC-011874.step1.return.json; step 2: test_data/TD-TC-011874.step2.void-return.json; step 3: test_data/TD-TC-011874.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL | business_scenario | request | TC-011875 |  | PASS | step 1: test_data/TD-TC-011875.step1.return.json; step 2: test_data/TD-TC-011875.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL | business_scenario | request | TC-011876 |  | PASS | test_data/TD-TC-011876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-C95CCD00 | BUYPASS ATL105 ECA/TeleCheck Debit Proprietary | TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-C95CCD00 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 ECA/TeleCheck Debit Proprietary
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011895** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe — TC-011895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011895.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011896** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe — TC-011896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011896.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011897** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe — TC-011897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011897.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011897.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011897.step2.totals.json`
  - **TC-011898** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe — TC-011898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011898.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011907** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011907.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011908** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011908.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011909** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011909.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011909.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011909.step2.totals.json`
  - **TC-011910** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011910.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011903** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback — TC-011903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011903.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011904** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback — TC-011904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011905** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback — TC-011905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011905.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011905.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011905.step2.totals.json`
  - **TC-011906** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback — TC-011906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011889** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe — TC-011889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011889.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011890** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe — TC-011890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011890.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011891** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe — TC-011891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011891.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011891.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011891.step2.totals.json`
  - **TC-011892** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe — TC-011892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011892.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011893** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe — TC-011893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011893.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011894** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe — TC-011894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011894.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011899** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed — TC-011899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011899.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011900** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed — TC-011900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011900.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011901** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed — TC-011901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011901.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011901.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011901.step2.totals.json`
  - **TC-011902** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed — TC-011902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011902.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011787** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011787.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011788** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011788.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011789** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011789.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011789.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011789.step2.completion.json`
  - **TC-011790** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011790.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011790.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011790.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011790.step3.reversal.json`
  - **TC-011791** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011791.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011791.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011791.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011791.step3.timeout-reversal.json`
  - **TC-011792** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011792.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011792.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011792.step2.completion.json`
  - **TC-011793** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011793.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011793.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011793.step2.completion.json`
  - **TC-011794** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011794.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011794.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011794.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011794.step3.totals.json`
  - **TC-011795** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011795.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011795.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011795.step2.totals.json`
  - **TC-011796** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011796.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011796.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011796.step2.completion.json`
  - **TC-011797** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011797.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011820** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011820.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011821** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011821.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011822** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011822.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011822.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011822.step2.completion.json`
  - **TC-011823** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011823.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011823.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011823.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011823.step3.reversal.json`
  - **TC-011824** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011824.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011824.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011824.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011824.step3.timeout-reversal.json`
  - **TC-011825** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011825.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011825.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011825.step2.completion.json`
  - **TC-011826** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011826.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011826.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011826.step2.completion.json`
  - **TC-011827** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011827.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011827.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011827.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011827.step3.totals.json`
  - **TC-011828** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011828.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011828.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011828.step2.totals.json`
  - **TC-011829** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011829.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011829.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011829.step2.completion.json`
  - **TC-011830** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011830.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011748** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011748.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011749** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011749.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011750** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011750.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011750.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011750.step2.completion.json`
  - **TC-011751** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011751.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011751.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011751.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011751.step3.reversal.json`
  - **TC-011752** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011752.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011752.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011752.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011752.step3.timeout-reversal.json`
  - **TC-011753** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011753.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011753.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011753.step2.completion.json`
  - **TC-011754** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011754.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011754.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011754.step2.completion.json`
  - **TC-011755** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011755.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011755.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011755.step2.completion.json`
  - **TC-011756** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011756.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011756.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011756.step2.completion.json`
  - **TC-011757** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011757.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011757.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011757.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011757.step3.totals.json`
  - **TC-011758** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011758.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011758.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011758.step2.totals.json`
  - **TC-011759** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011759.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011760** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip — TC-011760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011760.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011760.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011760.step2.completion.json`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011762** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011762.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011763** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011763.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011764** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011764.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011764.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011764.step2.completion.json`
  - **TC-011765** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011765.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011765.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011765.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011765.step3.reversal.json`
  - **TC-011766** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011766.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011766.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011766.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011766.step3.timeout-reversal.json`
  - **TC-011767** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011767.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011767.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011767.step2.completion.json`
  - **TC-011768** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011768.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011768.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011768.step2.completion.json`
  - **TC-011769** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011769.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011769.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011769.step2.completion.json`
  - **TC-011770** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011770.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011770.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011770.step2.completion.json`
  - **TC-011771** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011771.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011771.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011771.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011771.step3.totals.json`
  - **TC-011772** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011772.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011772.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011772.step2.totals.json`
  - **TC-011773** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011773.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011774** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip — TC-011774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011774.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011774.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011774.step2.completion.json`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011809** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011809.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011810** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011810.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011811** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011811.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011811.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011811.step2.completion.json`
  - **TC-011812** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011812.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011812.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011812.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011812.step3.reversal.json`
  - **TC-011813** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011813.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011813.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011813.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011813.step3.timeout-reversal.json`
  - **TC-011814** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011814.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011814.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011814.step2.completion.json`
  - **TC-011815** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011815.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011815.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011815.step2.completion.json`
  - **TC-011816** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011816.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011816.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011816.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011816.step3.totals.json`
  - **TC-011817** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011817.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011817.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011817.step2.totals.json`
  - **TC-011818** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011818.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011818.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011818.step2.completion.json`
  - **TC-011819** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback — TC-011819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011819.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011776** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011776.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011777** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011777.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011778** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011778.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011778.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011778.step2.completion.json`
  - **TC-011779** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011779.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011779.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011779.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011779.step3.reversal.json`
  - **TC-011780** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011780.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011780.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011780.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011780.step3.timeout-reversal.json`
  - **TC-011781** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011781.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011781.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011781.step2.completion.json`
  - **TC-011782** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011782.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011782.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011782.step2.completion.json`
  - **TC-011783** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011783.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011783.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011783.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011783.step3.totals.json`
  - **TC-011784** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011784.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011784.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011784.step2.totals.json`
  - **TC-011785** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe — TC-011785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011785.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011785.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011785.step2.completion.json`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011798** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011798.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011799** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011799.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011800** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011800.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011800.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011800.step2.completion.json`
  - **TC-011801** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011801.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011801.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011801.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011801.step3.reversal.json`
  - **TC-011802** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011802.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011802.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011802.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011802.step3.timeout-reversal.json`
  - **TC-011803** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011803.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011803.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011803.step2.completion.json`
  - **TC-011804** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011804.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011804.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011804.step2.completion.json`
  - **TC-011805** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011805.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011805.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011805.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011805.step3.totals.json`
  - **TC-011806** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011806.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011806.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011806.step2.totals.json`
  - **TC-011807** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011807.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011807.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011807.step2.completion.json`
  - **TC-011808** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed — TC-011808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011808.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011831** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011831.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011832** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011832.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011833** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011833.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011833.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-011833.step2.completion.json`
  - **TC-011834** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011834.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011834.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-011834.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011834.step3.totals.json`
  - **TC-011835** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011835.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011835.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011835.step2.totals.json`
  - **TC-011836** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011836.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011836.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-011836.step2.completion.json`
  - **TC-011837** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011837.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011838** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011838.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011839** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011839.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011840** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011840.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011841** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011841.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011842** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011842.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011843** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011843.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011844** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011844.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011737** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011737.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011738** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011738.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011739** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011739.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011739.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-011739.step2.moto-reversal.json`
  - **TC-011740** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011740.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011740.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011740.step2.timeout-reversal.json`
  - **TC-011741** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011741.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011741.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011741.step2.timeout-reversal.json`
  - **TC-011742** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011742.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011742.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011742.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011742.step3.moto-purchase.json`
  - **TC-011743** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011743.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011743.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-011743.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011743.step3.totals.json`
  - **TC-011744** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011744.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011744.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011744.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011744.step3.totals.json`
  - **TC-011745** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011745.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011745.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011745.step2.totals.json`
  - **TC-011746** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011746.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011747** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011747.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011611** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011611.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011612** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011612.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011614** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011614.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011615** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011615.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011616** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011616.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011618** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011618.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011619** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011619.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011623** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011623.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011624** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011624.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011625** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011625.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011626** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011626.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011626.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011626.step2.reversal.json`
  - **TC-011627** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011627.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011627.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011627.step2.timeout-reversal.json`
  - **TC-011628** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011628.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011628.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011628.step2.void.json`
  - **TC-011629** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011629.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011629.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011629.step2.timeout-reversal.json`
  - **TC-011630** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011630.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011630.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011630.step2.split-tender.json`
  - **TC-011631** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011631.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011631.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011631.step2.timeout-reversal.json`
  - **TC-011632** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011632.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011632.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011632.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011632.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011632.step4.timeout-reversal.json`
  - **TC-011633** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011633.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011633.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011633.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011633.step3.totals.json`
  - **TC-011634** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011634.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011634.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011634.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011634.step3.totals.json`
  - **TC-011635** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011635.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011635.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011635.step2.totals.json`
  - **TC-011638** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011638.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011639** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011639.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011641** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011641.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011705** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011705.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011706** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011706.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011708** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011708.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011709** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011709.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011710** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011710.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011712** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011712.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011713** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011713.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011717** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011717.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011718** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011718.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011719** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011719.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011720** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011720.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011721** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011721.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011721.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011721.step2.reversal.json`
  - **TC-011722** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011722.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011722.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011722.step2.timeout-reversal.json`
  - **TC-011723** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011723.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011723.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011723.step2.void.json`
  - **TC-011724** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011724.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011724.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011724.step2.timeout-reversal.json`
  - **TC-011725** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011725.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011725.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011725.step2.split-tender.json`
  - **TC-011726** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011726.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011726.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011726.step2.timeout-reversal.json`
  - **TC-011727** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011727.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011727.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011727.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011727.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011727.step4.timeout-reversal.json`
  - **TC-011728** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011728.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011728.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011728.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011728.step3.totals.json`
  - **TC-011729** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011729.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011729.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011729.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011729.step3.totals.json`
  - **TC-011730** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011730.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011730.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011730.step2.totals.json`
  - **TC-011733** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011733.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011734** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011734.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011736** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011736.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011510** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011510.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011511** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011511.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011513** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011513.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011514** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011514.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011515** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011515.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011517** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011517.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011518** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011518.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011522** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011522.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011523** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011523.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011524** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011524.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011525** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011525.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011527** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011527.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011527.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011527.step2.reversal.json`
  - **TC-011528** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011528.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011528.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011528.step2.timeout-reversal.json`
  - **TC-011529** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011529.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011529.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011529.step2.void.json`
  - **TC-011530** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011530.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011530.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011530.step2.timeout-reversal.json`
  - **TC-011531** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011531.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011531.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011531.step2.split-tender.json`
  - **TC-011532** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011532.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011532.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011532.step2.timeout-reversal.json`
  - **TC-011533** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011533.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011533.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011533.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011533.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011533.step4.timeout-reversal.json`
  - **TC-011534** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011534.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011534.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011534.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011534.step3.totals.json`
  - **TC-011535** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011535.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011535.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011535.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011535.step3.totals.json`
  - **TC-011536** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011536.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011536.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011536.step2.totals.json`
  - **TC-011540** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011540.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011542** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011542.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011915** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011915.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011917** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip — TC-011917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011917.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011543** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011543.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011544** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011544.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011546** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011546.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011547** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011547.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011548** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011548.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011550** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011550.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011551** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011551.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011555** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011555.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011556** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011556.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011557** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011557.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011559** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011559.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011559.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011559.step2.reversal.json`
  - **TC-011560** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011560.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011560.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011560.step2.timeout-reversal.json`
  - **TC-011561** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011561.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011561.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011561.step2.void.json`
  - **TC-011562** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011562.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011562.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011562.step2.timeout-reversal.json`
  - **TC-011563** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011563.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011563.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011563.step2.split-tender.json`
  - **TC-011564** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011564.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011564.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011564.step2.timeout-reversal.json`
  - **TC-011565** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011565.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011565.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011565.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011565.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011565.step4.timeout-reversal.json`
  - **TC-011566** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011566.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011566.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011566.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011566.step3.totals.json`
  - **TC-011567** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011567.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011567.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011567.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011567.step3.totals.json`
  - **TC-011568** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011568.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011568.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011568.step2.totals.json`
  - **TC-011572** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011572.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011574** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011574.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011914** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip — TC-011914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011914.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011674** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011674.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011675** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011675.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011677** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011677.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011678** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011678.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011679** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011679.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011681** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011681.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011682** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011682.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011686** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011686.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011687** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011687.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011688** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011688.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011689** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011689.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011689.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011689.step2.reversal.json`
  - **TC-011690** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011690.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011690.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011690.step2.timeout-reversal.json`
  - **TC-011691** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011691.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011691.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011691.step2.void.json`
  - **TC-011692** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011692.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011692.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011692.step2.timeout-reversal.json`
  - **TC-011693** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011693.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011693.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011693.step2.split-tender.json`
  - **TC-011694** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011694.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011694.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011694.step2.timeout-reversal.json`
  - **TC-011695** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011695.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011695.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011695.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011695.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011695.step4.timeout-reversal.json`
  - **TC-011696** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011696.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011696.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011696.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011696.step3.totals.json`
  - **TC-011697** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011697.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011697.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011697.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011697.step3.totals.json`
  - **TC-011698** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011698.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011698.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011698.step2.totals.json`
  - **TC-011701** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011701.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011702** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011702.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011704** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback — TC-011704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011704.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011575** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011575.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011576** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011576.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011578** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011578.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011579** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011579.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011580** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011580.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011582** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011582.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011583** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011583.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011587** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011587.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011588** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011588.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011589** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011589.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011590** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011590.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011591** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011591.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011592** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011592.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011593** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011593.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011593.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011593.step2.reversal.json`
  - **TC-011594** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011594.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011594.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011594.step2.timeout-reversal.json`
  - **TC-011595** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011595.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011595.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011595.step2.void.json`
  - **TC-011596** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011596.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011596.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011596.step2.timeout-reversal.json`
  - **TC-011597** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011597.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011597.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011597.step2.split-tender.json`
  - **TC-011598** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011598.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011598.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011598.step2.timeout-reversal.json`
  - **TC-011599** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011599.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011599.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011599.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011599.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011599.step4.timeout-reversal.json`
  - **TC-011600** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011600.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011600.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011600.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011600.step3.totals.json`
  - **TC-011601** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011601.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011601.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011601.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011601.step3.totals.json`
  - **TC-011602** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011602.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011602.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011602.step2.totals.json`
  - **TC-011606** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011606.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011608** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011608.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011609** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011610** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe — TC-011610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011610.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011642** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011642.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011643** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011643.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011645** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011645.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011646** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011646.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011647** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011647.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011649** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011649.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011650** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011650.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011654** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011654.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011655** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011655.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011656** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011656.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011657** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011657.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011658** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011658.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011658.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011658.step2.reversal.json`
  - **TC-011659** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011659.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011659.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011659.step2.timeout-reversal.json`
  - **TC-011660** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011660.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011660.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011660.step2.void.json`
  - **TC-011661** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011661.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011661.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011661.step2.timeout-reversal.json`
  - **TC-011662** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011662.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011662.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011662.step2.split-tender.json`
  - **TC-011663** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011663.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011663.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011663.step2.timeout-reversal.json`
  - **TC-011664** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011664.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011664.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011664.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011664.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011664.step4.timeout-reversal.json`
  - **TC-011665** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011665.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011665.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011665.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011665.step3.totals.json`
  - **TC-011666** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011666.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011666.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011666.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011666.step3.totals.json`
  - **TC-011667** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011667.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011667.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011667.step2.totals.json`
  - **TC-011670** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011670.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011671** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011671.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011673** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed — TC-011673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011673.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011865** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011865.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011866** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011866.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011867** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011867.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011867.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011867.step2.void-return.json`
  - **TC-011868** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011868.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011868.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011868.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011868.step3.totals.json`
  - **TC-011869** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011869.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011869.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011869.step2.totals.json`
  - **TC-011870** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011870.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011883** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011883.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011884** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011884.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011885** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011885.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011885.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011885.step2.void-return.json`
  - **TC-011886** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011886.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011886.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011886.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011886.step3.totals.json`
  - **TC-011887** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011887.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011887.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011887.step2.totals.json`
  - **TC-011888** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011888.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011845** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011845.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011846** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011846.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011847** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011847.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011847.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011847.step2.void-return.json`
  - **TC-011848** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011848.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011848.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011848.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011848.step3.totals.json`
  - **TC-011849** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011849.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011849.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011849.step2.totals.json`
  - **TC-011850** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011850.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011912** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011912.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-011913** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011913.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-011916** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip — TC-011916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011916.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011852** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip — TC-011852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011852.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011853** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip — TC-011853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011853.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011854** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip — TC-011854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011854.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011854.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011854.step2.void-return.json`
  - **TC-011855** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip — TC-011855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011855.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011855.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011855.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011855.step3.totals.json`
  - **TC-011856** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip — TC-011856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011856.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011856.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011856.step2.totals.json`
  - **TC-011857** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip — TC-011857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011857.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011877** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback — TC-011877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011877.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011878** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback — TC-011878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011878.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011879** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback — TC-011879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011879.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011879.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011879.step2.void-return.json`
  - **TC-011880** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback — TC-011880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011880.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011880.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011880.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011880.step3.totals.json`
  - **TC-011881** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback — TC-011881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011881.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011881.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011881.step2.totals.json`
  - **TC-011882** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback — TC-011882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011882.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011859** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe — TC-011859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011859.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011860** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe — TC-011860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011860.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011861** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe — TC-011861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011861.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011861.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011861.step2.void-return.json`
  - **TC-011862** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe — TC-011862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011862.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011862.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011862.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011862.step3.totals.json`
  - **TC-011863** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe — TC-011863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011863.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011863.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011863.step2.totals.json`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011871** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed — TC-011871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011871.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011872** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed — TC-011872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011872.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011873** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed — TC-011873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011873.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011873.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011873.step2.void-return.json`
  - **TC-011874** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed — TC-011874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011874.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011874.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011874.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011874.step3.totals.json`
  - **TC-011875** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed — TC-011875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011875.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011875.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011875.step2.totals.json`
  - **TC-011876** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed — TC-011876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011876.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-ECA_TELECHECK_DEBIT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 ECA/TeleCheck Debit Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
