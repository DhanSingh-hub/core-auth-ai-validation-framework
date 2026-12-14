# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-2c05fe0bac` · Filter `full-atl105` · Selection `{"network": ["UNOCAL_CORPORATION"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:41:05.193809+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:41:07.051031+00:00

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
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025776 |  | PASS | test_data/TD-TC-025776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025777 |  | PASS | test_data/TD-TC-025777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025778 |  | PASS | step 1: test_data/TD-TC-025778.step1.account-verification.json; step 2: test_data/TD-TC-025778.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025779 |  | PASS | test_data/TD-TC-025779.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-025788 |  | PASS | test_data/TD-TC-025788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-025789 |  | PASS | test_data/TD-TC-025789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-025790 |  | PASS | step 1: test_data/TD-TC-025790.step1.account-verification.json; step 2: test_data/TD-TC-025790.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-025791 |  | PASS | test_data/TD-TC-025791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-025784 |  | PASS | test_data/TD-TC-025784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-025785 |  | PASS | test_data/TD-TC-025785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-025786 |  | PASS | step 1: test_data/TD-TC-025786.step1.account-verification.json; step 2: test_data/TD-TC-025786.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-025787 |  | PASS | test_data/TD-TC-025787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-025770 |  | PASS | test_data/TD-TC-025770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-025771 |  | PASS | test_data/TD-TC-025771.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-025772 |  | PASS | step 1: test_data/TD-TC-025772.step1.account-verification.json; step 2: test_data/TD-TC-025772.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-025773 |  | PASS | test_data/TD-TC-025773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-025774 |  | PASS | test_data/TD-TC-025774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-025775 |  | PASS | test_data/TD-TC-025775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-025780 |  | PASS | test_data/TD-TC-025780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-025781 |  | PASS | test_data/TD-TC-025781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-025782 |  | PASS | step 1: test_data/TD-TC-025782.step1.account-verification.json; step 2: test_data/TD-TC-025782.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-025783 |  | PASS | test_data/TD-TC-025783.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025668 |  | PASS | test_data/TD-TC-025668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025669 |  | PASS | test_data/TD-TC-025669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025670 |  | PASS | step 1: test_data/TD-TC-025670.step1.auth-only.json; step 2: test_data/TD-TC-025670.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025671 |  | PASS | step 1: test_data/TD-TC-025671.step1.auth-only.json; step 2: test_data/TD-TC-025671.step2.completion.json; step 3: test_data/TD-TC-025671.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025672 |  | PASS | step 1: test_data/TD-TC-025672.step1.auth-only.json; step 2: test_data/TD-TC-025672.step2.completion.json; step 3: test_data/TD-TC-025672.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025673 |  | PASS | step 1: test_data/TD-TC-025673.step1.auth-only.json; step 2: test_data/TD-TC-025673.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025674 |  | PASS | step 1: test_data/TD-TC-025674.step1.auth-only.json; step 2: test_data/TD-TC-025674.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025675 |  | PASS | step 1: test_data/TD-TC-025675.step1.auth-only.json; step 2: test_data/TD-TC-025675.step2.completion.json; step 3: test_data/TD-TC-025675.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025676 |  | PASS | step 1: test_data/TD-TC-025676.step1.auth-only.json; step 2: test_data/TD-TC-025676.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025677 |  | PASS | step 1: test_data/TD-TC-025677.step1.auth-only.json; step 2: test_data/TD-TC-025677.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025678 |  | PASS | test_data/TD-TC-025678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025701 |  | PASS | test_data/TD-TC-025701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025702 |  | PASS | test_data/TD-TC-025702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025703 |  | PASS | step 1: test_data/TD-TC-025703.step1.auth-only.json; step 2: test_data/TD-TC-025703.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025704 |  | PASS | step 1: test_data/TD-TC-025704.step1.auth-only.json; step 2: test_data/TD-TC-025704.step2.completion.json; step 3: test_data/TD-TC-025704.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025705 |  | PASS | step 1: test_data/TD-TC-025705.step1.auth-only.json; step 2: test_data/TD-TC-025705.step2.completion.json; step 3: test_data/TD-TC-025705.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025706 |  | PASS | step 1: test_data/TD-TC-025706.step1.auth-only.json; step 2: test_data/TD-TC-025706.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025707 |  | PASS | step 1: test_data/TD-TC-025707.step1.auth-only.json; step 2: test_data/TD-TC-025707.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025708 |  | PASS | step 1: test_data/TD-TC-025708.step1.auth-only.json; step 2: test_data/TD-TC-025708.step2.completion.json; step 3: test_data/TD-TC-025708.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025709 |  | PASS | step 1: test_data/TD-TC-025709.step1.auth-only.json; step 2: test_data/TD-TC-025709.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025710 |  | PASS | step 1: test_data/TD-TC-025710.step1.auth-only.json; step 2: test_data/TD-TC-025710.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025711 |  | PASS | test_data/TD-TC-025711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025629 |  | PASS | test_data/TD-TC-025629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025630 |  | PASS | test_data/TD-TC-025630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025631 |  | PASS | step 1: test_data/TD-TC-025631.step1.auth-only.json; step 2: test_data/TD-TC-025631.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025632 |  | PASS | step 1: test_data/TD-TC-025632.step1.auth-only.json; step 2: test_data/TD-TC-025632.step2.completion.json; step 3: test_data/TD-TC-025632.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025633 |  | PASS | step 1: test_data/TD-TC-025633.step1.auth-only.json; step 2: test_data/TD-TC-025633.step2.completion.json; step 3: test_data/TD-TC-025633.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025634 |  | PASS | step 1: test_data/TD-TC-025634.step1.auth-only.json; step 2: test_data/TD-TC-025634.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025635 |  | PASS | step 1: test_data/TD-TC-025635.step1.auth-only.json; step 2: test_data/TD-TC-025635.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025636 |  | PASS | step 1: test_data/TD-TC-025636.step1.auth-only.json; step 2: test_data/TD-TC-025636.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025637 |  | PASS | step 1: test_data/TD-TC-025637.step1.auth-only.json; step 2: test_data/TD-TC-025637.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025638 |  | PASS | step 1: test_data/TD-TC-025638.step1.auth-only.json; step 2: test_data/TD-TC-025638.step2.completion.json; step 3: test_data/TD-TC-025638.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025639 |  | PASS | step 1: test_data/TD-TC-025639.step1.auth-only.json; step 2: test_data/TD-TC-025639.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025640 |  | PASS | test_data/TD-TC-025640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025641 |  | PASS | step 1: test_data/TD-TC-025641.step1.auth-only.json; step 2: test_data/TD-TC-025641.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025643 |  | PASS | test_data/TD-TC-025643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025644 |  | PASS | test_data/TD-TC-025644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025645 |  | PASS | step 1: test_data/TD-TC-025645.step1.auth-only.json; step 2: test_data/TD-TC-025645.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025646 |  | PASS | step 1: test_data/TD-TC-025646.step1.auth-only.json; step 2: test_data/TD-TC-025646.step2.completion.json; step 3: test_data/TD-TC-025646.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025647 |  | PASS | step 1: test_data/TD-TC-025647.step1.auth-only.json; step 2: test_data/TD-TC-025647.step2.completion.json; step 3: test_data/TD-TC-025647.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025648 |  | PASS | step 1: test_data/TD-TC-025648.step1.auth-only.json; step 2: test_data/TD-TC-025648.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025649 |  | PASS | step 1: test_data/TD-TC-025649.step1.auth-only.json; step 2: test_data/TD-TC-025649.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025650 |  | PASS | step 1: test_data/TD-TC-025650.step1.auth-only.json; step 2: test_data/TD-TC-025650.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025651 |  | PASS | step 1: test_data/TD-TC-025651.step1.auth-only.json; step 2: test_data/TD-TC-025651.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025652 |  | PASS | step 1: test_data/TD-TC-025652.step1.auth-only.json; step 2: test_data/TD-TC-025652.step2.completion.json; step 3: test_data/TD-TC-025652.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025653 |  | PASS | step 1: test_data/TD-TC-025653.step1.auth-only.json; step 2: test_data/TD-TC-025653.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025654 |  | PASS | test_data/TD-TC-025654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025655 |  | PASS | step 1: test_data/TD-TC-025655.step1.auth-only.json; step 2: test_data/TD-TC-025655.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025690 |  | PASS | test_data/TD-TC-025690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025691 |  | PASS | test_data/TD-TC-025691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025692 |  | PASS | step 1: test_data/TD-TC-025692.step1.auth-only.json; step 2: test_data/TD-TC-025692.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025693 |  | PASS | step 1: test_data/TD-TC-025693.step1.auth-only.json; step 2: test_data/TD-TC-025693.step2.completion.json; step 3: test_data/TD-TC-025693.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025694 |  | PASS | step 1: test_data/TD-TC-025694.step1.auth-only.json; step 2: test_data/TD-TC-025694.step2.completion.json; step 3: test_data/TD-TC-025694.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025695 |  | PASS | step 1: test_data/TD-TC-025695.step1.auth-only.json; step 2: test_data/TD-TC-025695.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025696 |  | PASS | step 1: test_data/TD-TC-025696.step1.auth-only.json; step 2: test_data/TD-TC-025696.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025697 |  | PASS | step 1: test_data/TD-TC-025697.step1.auth-only.json; step 2: test_data/TD-TC-025697.step2.completion.json; step 3: test_data/TD-TC-025697.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025698 |  | PASS | step 1: test_data/TD-TC-025698.step1.auth-only.json; step 2: test_data/TD-TC-025698.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025699 |  | PASS | step 1: test_data/TD-TC-025699.step1.auth-only.json; step 2: test_data/TD-TC-025699.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025700 |  | PASS | test_data/TD-TC-025700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025657 |  | PASS | test_data/TD-TC-025657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025658 |  | PASS | test_data/TD-TC-025658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025659 |  | PASS | step 1: test_data/TD-TC-025659.step1.auth-only.json; step 2: test_data/TD-TC-025659.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025660 |  | PASS | step 1: test_data/TD-TC-025660.step1.auth-only.json; step 2: test_data/TD-TC-025660.step2.completion.json; step 3: test_data/TD-TC-025660.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025661 |  | PASS | step 1: test_data/TD-TC-025661.step1.auth-only.json; step 2: test_data/TD-TC-025661.step2.completion.json; step 3: test_data/TD-TC-025661.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025662 |  | PASS | step 1: test_data/TD-TC-025662.step1.auth-only.json; step 2: test_data/TD-TC-025662.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025663 |  | PASS | step 1: test_data/TD-TC-025663.step1.auth-only.json; step 2: test_data/TD-TC-025663.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025664 |  | PASS | step 1: test_data/TD-TC-025664.step1.auth-only.json; step 2: test_data/TD-TC-025664.step2.completion.json; step 3: test_data/TD-TC-025664.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025665 |  | PASS | step 1: test_data/TD-TC-025665.step1.auth-only.json; step 2: test_data/TD-TC-025665.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025666 |  | PASS | step 1: test_data/TD-TC-025666.step1.auth-only.json; step 2: test_data/TD-TC-025666.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025679 |  | PASS | test_data/TD-TC-025679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025680 |  | PASS | test_data/TD-TC-025680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025681 |  | PASS | step 1: test_data/TD-TC-025681.step1.auth-only.json; step 2: test_data/TD-TC-025681.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025682 |  | PASS | step 1: test_data/TD-TC-025682.step1.auth-only.json; step 2: test_data/TD-TC-025682.step2.completion.json; step 3: test_data/TD-TC-025682.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025683 |  | PASS | step 1: test_data/TD-TC-025683.step1.auth-only.json; step 2: test_data/TD-TC-025683.step2.completion.json; step 3: test_data/TD-TC-025683.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025684 |  | PASS | step 1: test_data/TD-TC-025684.step1.auth-only.json; step 2: test_data/TD-TC-025684.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025685 |  | PASS | step 1: test_data/TD-TC-025685.step1.auth-only.json; step 2: test_data/TD-TC-025685.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025686 |  | PASS | step 1: test_data/TD-TC-025686.step1.auth-only.json; step 2: test_data/TD-TC-025686.step2.completion.json; step 3: test_data/TD-TC-025686.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025687 |  | PASS | step 1: test_data/TD-TC-025687.step1.auth-only.json; step 2: test_data/TD-TC-025687.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025688 |  | PASS | step 1: test_data/TD-TC-025688.step1.auth-only.json; step 2: test_data/TD-TC-025688.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-025689 |  | PASS | test_data/TD-TC-025689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025712 |  | PASS | test_data/TD-TC-025712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025713 |  | PASS | test_data/TD-TC-025713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025714 |  | PASS | step 1: test_data/TD-TC-025714.step1.moto-auth-only.json; step 2: test_data/TD-TC-025714.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025715 |  | PASS | step 1: test_data/TD-TC-025715.step1.moto-auth-only.json; step 2: test_data/TD-TC-025715.step2.completion.json; step 3: test_data/TD-TC-025715.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025716 |  | PASS | step 1: test_data/TD-TC-025716.step1.moto-auth-only.json; step 2: test_data/TD-TC-025716.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025717 |  | PASS | step 1: test_data/TD-TC-025717.step1.moto-auth-only.json; step 2: test_data/TD-TC-025717.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025718 |  | PASS | test_data/TD-TC-025718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025719 |  | PASS | test_data/TD-TC-025719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025720 |  | PASS | test_data/TD-TC-025720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025721 |  | PASS | test_data/TD-TC-025721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025722 |  | PASS | test_data/TD-TC-025722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025723 |  | PASS | test_data/TD-TC-025723.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025724 |  | PASS | test_data/TD-TC-025724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-025725 |  | PASS | test_data/TD-TC-025725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025618 |  | PASS | test_data/TD-TC-025618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025619 |  | PASS | test_data/TD-TC-025619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025620 |  | PASS | step 1: test_data/TD-TC-025620.step1.moto-purchase.json; step 2: test_data/TD-TC-025620.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025621 |  | PASS | step 1: test_data/TD-TC-025621.step1.moto-purchase.json; step 2: test_data/TD-TC-025621.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025622 |  | PASS | step 1: test_data/TD-TC-025622.step1.moto-purchase.json; step 2: test_data/TD-TC-025622.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025623 |  | PASS | step 1: test_data/TD-TC-025623.step1.moto-purchase.json; step 2: test_data/TD-TC-025623.step2.timeout-reversal.json; step 3: test_data/TD-TC-025623.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025624 |  | PASS | step 1: test_data/TD-TC-025624.step1.moto-purchase.json; step 2: test_data/TD-TC-025624.step2.moto-reversal.json; step 3: test_data/TD-TC-025624.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025625 |  | PASS | step 1: test_data/TD-TC-025625.step1.moto-purchase.json; step 2: test_data/TD-TC-025625.step2.timeout-reversal.json; step 3: test_data/TD-TC-025625.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025626 |  | PASS | step 1: test_data/TD-TC-025626.step1.moto-purchase.json; step 2: test_data/TD-TC-025626.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025627 |  | PASS | test_data/TD-TC-025627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-025628 |  | PASS | test_data/TD-TC-025628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025492 |  | PASS | test_data/TD-TC-025492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025493 |  | PASS | test_data/TD-TC-025493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025495 |  | PASS | test_data/TD-TC-025495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025496 |  | PASS | test_data/TD-TC-025496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025497 |  | PASS | test_data/TD-TC-025497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025499 |  | PASS | test_data/TD-TC-025499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025500 |  | PASS | test_data/TD-TC-025500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025504 |  | PASS | test_data/TD-TC-025504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025505 |  | PASS | test_data/TD-TC-025505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025506 |  | PASS | test_data/TD-TC-025506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025507 |  | PASS | step 1: test_data/TD-TC-025507.step1.purchase.json; step 2: test_data/TD-TC-025507.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025508 |  | PASS | step 1: test_data/TD-TC-025508.step1.purchase.json; step 2: test_data/TD-TC-025508.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025509 |  | PASS | step 1: test_data/TD-TC-025509.step1.purchase.json; step 2: test_data/TD-TC-025509.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025510 |  | PASS | step 1: test_data/TD-TC-025510.step1.purchase.json; step 2: test_data/TD-TC-025510.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025511 |  | PASS | step 1: test_data/TD-TC-025511.step1.purchase.json; step 2: test_data/TD-TC-025511.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025512 |  | PASS | step 1: test_data/TD-TC-025512.step1.purchase.json; step 2: test_data/TD-TC-025512.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025513 |  | PASS | step 1: test_data/TD-TC-025513.step1.purchase.json; step 2: test_data/TD-TC-025513.step2.timeout-reversal.json; step 3: test_data/TD-TC-025513.step3.timeout-reversal.json; step 4: test_data/TD-TC-025513.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025514 |  | PASS | step 1: test_data/TD-TC-025514.step1.purchase.json; step 2: test_data/TD-TC-025514.step2.reversal.json; step 3: test_data/TD-TC-025514.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025515 |  | PASS | step 1: test_data/TD-TC-025515.step1.purchase.json; step 2: test_data/TD-TC-025515.step2.timeout-reversal.json; step 3: test_data/TD-TC-025515.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025516 |  | PASS | step 1: test_data/TD-TC-025516.step1.purchase.json; step 2: test_data/TD-TC-025516.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025519 |  | PASS | test_data/TD-TC-025519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025520 |  | PASS | test_data/TD-TC-025520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025522 |  | PASS | test_data/TD-TC-025522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025586 |  | PASS | test_data/TD-TC-025586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025587 |  | PASS | test_data/TD-TC-025587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025589 |  | PASS | test_data/TD-TC-025589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025590 |  | PASS | test_data/TD-TC-025590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025591 |  | PASS | test_data/TD-TC-025591.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025593 |  | PASS | test_data/TD-TC-025593.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025594 |  | PASS | test_data/TD-TC-025594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025598 |  | PASS | test_data/TD-TC-025598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025599 |  | PASS | test_data/TD-TC-025599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025600 |  | PASS | test_data/TD-TC-025600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025601 |  | PASS | test_data/TD-TC-025601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025602 |  | PASS | step 1: test_data/TD-TC-025602.step1.purchase.json; step 2: test_data/TD-TC-025602.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025603 |  | PASS | step 1: test_data/TD-TC-025603.step1.purchase.json; step 2: test_data/TD-TC-025603.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025604 |  | PASS | step 1: test_data/TD-TC-025604.step1.purchase.json; step 2: test_data/TD-TC-025604.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025605 |  | PASS | step 1: test_data/TD-TC-025605.step1.purchase.json; step 2: test_data/TD-TC-025605.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025606 |  | PASS | step 1: test_data/TD-TC-025606.step1.purchase.json; step 2: test_data/TD-TC-025606.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025607 |  | PASS | step 1: test_data/TD-TC-025607.step1.purchase.json; step 2: test_data/TD-TC-025607.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025608 |  | PASS | step 1: test_data/TD-TC-025608.step1.purchase.json; step 2: test_data/TD-TC-025608.step2.timeout-reversal.json; step 3: test_data/TD-TC-025608.step3.timeout-reversal.json; step 4: test_data/TD-TC-025608.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025609 |  | PASS | step 1: test_data/TD-TC-025609.step1.purchase.json; step 2: test_data/TD-TC-025609.step2.reversal.json; step 3: test_data/TD-TC-025609.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025610 |  | PASS | step 1: test_data/TD-TC-025610.step1.purchase.json; step 2: test_data/TD-TC-025610.step2.timeout-reversal.json; step 3: test_data/TD-TC-025610.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025611 |  | PASS | step 1: test_data/TD-TC-025611.step1.purchase.json; step 2: test_data/TD-TC-025611.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025614 |  | PASS | test_data/TD-TC-025614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025615 |  | PASS | test_data/TD-TC-025615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025617 |  | PASS | test_data/TD-TC-025617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025391 |  | PASS | test_data/TD-TC-025391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025392 |  | PASS | test_data/TD-TC-025392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025394 |  | PASS | test_data/TD-TC-025394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025395 |  | PASS | test_data/TD-TC-025395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025396 |  | PASS | test_data/TD-TC-025396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025398 |  | PASS | test_data/TD-TC-025398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025399 |  | PASS | test_data/TD-TC-025399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025403 |  | PASS | test_data/TD-TC-025403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025404 |  | PASS | test_data/TD-TC-025404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025405 |  | PASS | test_data/TD-TC-025405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025406 |  | PASS | test_data/TD-TC-025406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025408 |  | PASS | step 1: test_data/TD-TC-025408.step1.purchase.json; step 2: test_data/TD-TC-025408.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025409 |  | PASS | step 1: test_data/TD-TC-025409.step1.purchase.json; step 2: test_data/TD-TC-025409.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025410 |  | PASS | step 1: test_data/TD-TC-025410.step1.purchase.json; step 2: test_data/TD-TC-025410.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025411 |  | PASS | step 1: test_data/TD-TC-025411.step1.purchase.json; step 2: test_data/TD-TC-025411.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025412 |  | PASS | step 1: test_data/TD-TC-025412.step1.purchase.json; step 2: test_data/TD-TC-025412.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025413 |  | PASS | step 1: test_data/TD-TC-025413.step1.purchase.json; step 2: test_data/TD-TC-025413.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025414 |  | PASS | step 1: test_data/TD-TC-025414.step1.purchase.json; step 2: test_data/TD-TC-025414.step2.timeout-reversal.json; step 3: test_data/TD-TC-025414.step3.timeout-reversal.json; step 4: test_data/TD-TC-025414.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025415 |  | PASS | step 1: test_data/TD-TC-025415.step1.purchase.json; step 2: test_data/TD-TC-025415.step2.reversal.json; step 3: test_data/TD-TC-025415.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025416 |  | PASS | step 1: test_data/TD-TC-025416.step1.purchase.json; step 2: test_data/TD-TC-025416.step2.timeout-reversal.json; step 3: test_data/TD-TC-025416.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025417 |  | PASS | step 1: test_data/TD-TC-025417.step1.purchase.json; step 2: test_data/TD-TC-025417.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025421 |  | PASS | test_data/TD-TC-025421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025423 |  | PASS | test_data/TD-TC-025423.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025796 |  | PASS | test_data/TD-TC-025796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-025798 |  | PASS | test_data/TD-TC-025798.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025424 |  | PASS | test_data/TD-TC-025424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025425 |  | PASS | test_data/TD-TC-025425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025427 |  | PASS | test_data/TD-TC-025427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025428 |  | PASS | test_data/TD-TC-025428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025429 |  | PASS | test_data/TD-TC-025429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025431 |  | PASS | test_data/TD-TC-025431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025432 |  | PASS | test_data/TD-TC-025432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025436 |  | PASS | test_data/TD-TC-025436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025437 |  | PASS | test_data/TD-TC-025437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025438 |  | PASS | test_data/TD-TC-025438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025440 |  | PASS | step 1: test_data/TD-TC-025440.step1.purchase.json; step 2: test_data/TD-TC-025440.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025441 |  | PASS | step 1: test_data/TD-TC-025441.step1.purchase.json; step 2: test_data/TD-TC-025441.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025442 |  | PASS | step 1: test_data/TD-TC-025442.step1.purchase.json; step 2: test_data/TD-TC-025442.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025443 |  | PASS | step 1: test_data/TD-TC-025443.step1.purchase.json; step 2: test_data/TD-TC-025443.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025444 |  | PASS | step 1: test_data/TD-TC-025444.step1.purchase.json; step 2: test_data/TD-TC-025444.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025445 |  | PASS | step 1: test_data/TD-TC-025445.step1.purchase.json; step 2: test_data/TD-TC-025445.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025446 |  | PASS | step 1: test_data/TD-TC-025446.step1.purchase.json; step 2: test_data/TD-TC-025446.step2.timeout-reversal.json; step 3: test_data/TD-TC-025446.step3.timeout-reversal.json; step 4: test_data/TD-TC-025446.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025447 |  | PASS | step 1: test_data/TD-TC-025447.step1.purchase.json; step 2: test_data/TD-TC-025447.step2.reversal.json; step 3: test_data/TD-TC-025447.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025448 |  | PASS | step 1: test_data/TD-TC-025448.step1.purchase.json; step 2: test_data/TD-TC-025448.step2.timeout-reversal.json; step 3: test_data/TD-TC-025448.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025449 |  | PASS | step 1: test_data/TD-TC-025449.step1.purchase.json; step 2: test_data/TD-TC-025449.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025453 |  | PASS | test_data/TD-TC-025453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025455 |  | PASS | test_data/TD-TC-025455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025795 |  | PASS | test_data/TD-TC-025795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025555 |  | PASS | test_data/TD-TC-025555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025556 |  | PASS | test_data/TD-TC-025556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025558 |  | PASS | test_data/TD-TC-025558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025559 |  | PASS | test_data/TD-TC-025559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025560 |  | PASS | test_data/TD-TC-025560.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025562 |  | PASS | test_data/TD-TC-025562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025563 |  | PASS | test_data/TD-TC-025563.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025567 |  | PASS | test_data/TD-TC-025567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025568 |  | PASS | test_data/TD-TC-025568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025569 |  | PASS | test_data/TD-TC-025569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025570 |  | PASS | step 1: test_data/TD-TC-025570.step1.purchase.json; step 2: test_data/TD-TC-025570.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025571 |  | PASS | step 1: test_data/TD-TC-025571.step1.purchase.json; step 2: test_data/TD-TC-025571.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025572 |  | PASS | step 1: test_data/TD-TC-025572.step1.purchase.json; step 2: test_data/TD-TC-025572.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025573 |  | PASS | step 1: test_data/TD-TC-025573.step1.purchase.json; step 2: test_data/TD-TC-025573.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025574 |  | PASS | step 1: test_data/TD-TC-025574.step1.purchase.json; step 2: test_data/TD-TC-025574.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025575 |  | PASS | step 1: test_data/TD-TC-025575.step1.purchase.json; step 2: test_data/TD-TC-025575.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025576 |  | PASS | step 1: test_data/TD-TC-025576.step1.purchase.json; step 2: test_data/TD-TC-025576.step2.timeout-reversal.json; step 3: test_data/TD-TC-025576.step3.timeout-reversal.json; step 4: test_data/TD-TC-025576.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025577 |  | PASS | step 1: test_data/TD-TC-025577.step1.purchase.json; step 2: test_data/TD-TC-025577.step2.reversal.json; step 3: test_data/TD-TC-025577.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025578 |  | PASS | step 1: test_data/TD-TC-025578.step1.purchase.json; step 2: test_data/TD-TC-025578.step2.timeout-reversal.json; step 3: test_data/TD-TC-025578.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025579 |  | PASS | step 1: test_data/TD-TC-025579.step1.purchase.json; step 2: test_data/TD-TC-025579.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025582 |  | PASS | test_data/TD-TC-025582.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025583 |  | PASS | test_data/TD-TC-025583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025585 |  | PASS | test_data/TD-TC-025585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025456 |  | PASS | test_data/TD-TC-025456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025457 |  | PASS | test_data/TD-TC-025457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025459 |  | PASS | test_data/TD-TC-025459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025460 |  | PASS | test_data/TD-TC-025460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025461 |  | PASS | test_data/TD-TC-025461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025463 |  | PASS | test_data/TD-TC-025463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025464 |  | PASS | test_data/TD-TC-025464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025468 |  | PASS | test_data/TD-TC-025468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025469 |  | PASS | test_data/TD-TC-025469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025470 |  | PASS | test_data/TD-TC-025470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025471 |  | PASS | test_data/TD-TC-025471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025472 |  | PASS | test_data/TD-TC-025472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025473 |  | PASS | test_data/TD-TC-025473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025474 |  | PASS | step 1: test_data/TD-TC-025474.step1.purchase.json; step 2: test_data/TD-TC-025474.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025475 |  | PASS | step 1: test_data/TD-TC-025475.step1.purchase.json; step 2: test_data/TD-TC-025475.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025476 |  | PASS | step 1: test_data/TD-TC-025476.step1.purchase.json; step 2: test_data/TD-TC-025476.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025477 |  | PASS | step 1: test_data/TD-TC-025477.step1.purchase.json; step 2: test_data/TD-TC-025477.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025478 |  | PASS | step 1: test_data/TD-TC-025478.step1.purchase.json; step 2: test_data/TD-TC-025478.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025479 |  | PASS | step 1: test_data/TD-TC-025479.step1.purchase.json; step 2: test_data/TD-TC-025479.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025480 |  | PASS | step 1: test_data/TD-TC-025480.step1.purchase.json; step 2: test_data/TD-TC-025480.step2.timeout-reversal.json; step 3: test_data/TD-TC-025480.step3.timeout-reversal.json; step 4: test_data/TD-TC-025480.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025481 |  | PASS | step 1: test_data/TD-TC-025481.step1.purchase.json; step 2: test_data/TD-TC-025481.step2.reversal.json; step 3: test_data/TD-TC-025481.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025482 |  | PASS | step 1: test_data/TD-TC-025482.step1.purchase.json; step 2: test_data/TD-TC-025482.step2.timeout-reversal.json; step 3: test_data/TD-TC-025482.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025483 |  | PASS | step 1: test_data/TD-TC-025483.step1.purchase.json; step 2: test_data/TD-TC-025483.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025487 |  | PASS | test_data/TD-TC-025487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025489 |  | PASS | test_data/TD-TC-025489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025490 |  | PASS | test_data/TD-TC-025490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025491 |  | PASS | test_data/TD-TC-025491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025523 |  | PASS | test_data/TD-TC-025523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025524 |  | PASS | test_data/TD-TC-025524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025526 |  | PASS | test_data/TD-TC-025526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025527 |  | PASS | test_data/TD-TC-025527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025528 |  | PASS | test_data/TD-TC-025528.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025530 |  | PASS | test_data/TD-TC-025530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025531 |  | PASS | test_data/TD-TC-025531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025535 |  | PASS | test_data/TD-TC-025535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025536 |  | PASS | test_data/TD-TC-025536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025537 |  | PASS | test_data/TD-TC-025537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025538 |  | PASS | test_data/TD-TC-025538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025539 |  | PASS | step 1: test_data/TD-TC-025539.step1.purchase.json; step 2: test_data/TD-TC-025539.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025540 |  | PASS | step 1: test_data/TD-TC-025540.step1.purchase.json; step 2: test_data/TD-TC-025540.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025541 |  | PASS | step 1: test_data/TD-TC-025541.step1.purchase.json; step 2: test_data/TD-TC-025541.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025542 |  | PASS | step 1: test_data/TD-TC-025542.step1.purchase.json; step 2: test_data/TD-TC-025542.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025543 |  | PASS | step 1: test_data/TD-TC-025543.step1.purchase.json; step 2: test_data/TD-TC-025543.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025544 |  | PASS | step 1: test_data/TD-TC-025544.step1.purchase.json; step 2: test_data/TD-TC-025544.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025545 |  | PASS | step 1: test_data/TD-TC-025545.step1.purchase.json; step 2: test_data/TD-TC-025545.step2.timeout-reversal.json; step 3: test_data/TD-TC-025545.step3.timeout-reversal.json; step 4: test_data/TD-TC-025545.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025546 |  | PASS | step 1: test_data/TD-TC-025546.step1.purchase.json; step 2: test_data/TD-TC-025546.step2.reversal.json; step 3: test_data/TD-TC-025546.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025547 |  | PASS | step 1: test_data/TD-TC-025547.step1.purchase.json; step 2: test_data/TD-TC-025547.step2.timeout-reversal.json; step 3: test_data/TD-TC-025547.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025548 |  | PASS | step 1: test_data/TD-TC-025548.step1.purchase.json; step 2: test_data/TD-TC-025548.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025551 |  | PASS | test_data/TD-TC-025551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025552 |  | PASS | test_data/TD-TC-025552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-025554 |  | PASS | test_data/TD-TC-025554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025746 |  | PASS | test_data/TD-TC-025746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025747 |  | PASS | test_data/TD-TC-025747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025748 |  | PASS | step 1: test_data/TD-TC-025748.step1.return.json; step 2: test_data/TD-TC-025748.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025749 |  | PASS | step 1: test_data/TD-TC-025749.step1.return.json; step 2: test_data/TD-TC-025749.step2.void-return.json; step 3: test_data/TD-TC-025749.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025750 |  | PASS | step 1: test_data/TD-TC-025750.step1.return.json; step 2: test_data/TD-TC-025750.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025751 |  | PASS | test_data/TD-TC-025751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025764 |  | PASS | test_data/TD-TC-025764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025765 |  | PASS | test_data/TD-TC-025765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025766 |  | PASS | step 1: test_data/TD-TC-025766.step1.return.json; step 2: test_data/TD-TC-025766.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025767 |  | PASS | step 1: test_data/TD-TC-025767.step1.return.json; step 2: test_data/TD-TC-025767.step2.void-return.json; step 3: test_data/TD-TC-025767.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025768 |  | PASS | step 1: test_data/TD-TC-025768.step1.return.json; step 2: test_data/TD-TC-025768.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025769 |  | PASS | test_data/TD-TC-025769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025726 |  | PASS | test_data/TD-TC-025726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025727 |  | PASS | test_data/TD-TC-025727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025728 |  | PASS | step 1: test_data/TD-TC-025728.step1.return.json; step 2: test_data/TD-TC-025728.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025729 |  | PASS | step 1: test_data/TD-TC-025729.step1.return.json; step 2: test_data/TD-TC-025729.step2.void-return.json; step 3: test_data/TD-TC-025729.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025730 |  | PASS | step 1: test_data/TD-TC-025730.step1.return.json; step 2: test_data/TD-TC-025730.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025731 |  | PASS | test_data/TD-TC-025731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025793 |  | PASS | test_data/TD-TC-025793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025794 |  | PASS | test_data/TD-TC-025794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-025797 |  | PASS | test_data/TD-TC-025797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025733 |  | PASS | test_data/TD-TC-025733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025734 |  | PASS | test_data/TD-TC-025734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025735 |  | PASS | step 1: test_data/TD-TC-025735.step1.return.json; step 2: test_data/TD-TC-025735.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025736 |  | PASS | step 1: test_data/TD-TC-025736.step1.return.json; step 2: test_data/TD-TC-025736.step2.void-return.json; step 3: test_data/TD-TC-025736.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025737 |  | PASS | step 1: test_data/TD-TC-025737.step1.return.json; step 2: test_data/TD-TC-025737.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025738 |  | PASS | test_data/TD-TC-025738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-025758 |  | PASS | test_data/TD-TC-025758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-025759 |  | PASS | test_data/TD-TC-025759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-025760 |  | PASS | step 1: test_data/TD-TC-025760.step1.return.json; step 2: test_data/TD-TC-025760.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-025761 |  | PASS | step 1: test_data/TD-TC-025761.step1.return.json; step 2: test_data/TD-TC-025761.step2.void-return.json; step 3: test_data/TD-TC-025761.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-025762 |  | PASS | step 1: test_data/TD-TC-025762.step1.return.json; step 2: test_data/TD-TC-025762.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-025763 |  | PASS | test_data/TD-TC-025763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-025740 |  | PASS | test_data/TD-TC-025740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-025741 |  | PASS | test_data/TD-TC-025741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-025742 |  | PASS | step 1: test_data/TD-TC-025742.step1.return.json; step 2: test_data/TD-TC-025742.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-025743 |  | PASS | step 1: test_data/TD-TC-025743.step1.return.json; step 2: test_data/TD-TC-025743.step2.void-return.json; step 3: test_data/TD-TC-025743.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-025744 |  | PASS | step 1: test_data/TD-TC-025744.step1.return.json; step 2: test_data/TD-TC-025744.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-025752 |  | PASS | test_data/TD-TC-025752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-025753 |  | PASS | test_data/TD-TC-025753.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-025754 |  | PASS | step 1: test_data/TD-TC-025754.step1.return.json; step 2: test_data/TD-TC-025754.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-025755 |  | PASS | step 1: test_data/TD-TC-025755.step1.return.json; step 2: test_data/TD-TC-025755.step2.void-return.json; step 3: test_data/TD-TC-025755.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-025756 |  | PASS | step 1: test_data/TD-TC-025756.step1.return.json; step 2: test_data/TD-TC-025756.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-025757 |  | PASS | test_data/TD-TC-025757.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-536FB08E | BUYPASS ATL105 Unocal Corporation Proprietary | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-536FB08E — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Unocal Corporation Proprietary
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025776** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-025776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025776.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025777** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-025777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025777.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025778** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-025778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025778.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-025778.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025778.step2.totals.json`
  - **TC-025779** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-025779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025779.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025788** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-025788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025788.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025789** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-025789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025789.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025790** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-025790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025790.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-025790.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025790.step2.totals.json`
  - **TC-025791** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-025791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025791.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025784** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback — TC-025784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025784.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025785** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback — TC-025785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025785.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025786** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback — TC-025786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025786.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-025786.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025786.step2.totals.json`
  - **TC-025787** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback — TC-025787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025787.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025770** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe — TC-025770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025770.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025771** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe — TC-025771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025771.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025772** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe — TC-025772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025772.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-025772.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025772.step2.totals.json`
  - **TC-025773** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe — TC-025773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025773.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025774** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe — TC-025774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025774.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025775** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe — TC-025775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025775.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025780** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed — TC-025780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025780.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025781** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed — TC-025781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025781.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-025782** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed — TC-025782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025782.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-025782.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025782.step2.totals.json`
  - **TC-025783** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed — TC-025783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025783.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025668** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025668.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025669** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025669.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025670** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025670.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025670.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025670.step2.completion.json`
  - **TC-025671** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025671.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025671.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025671.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025671.step3.reversal.json`
  - **TC-025672** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025672.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025672.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025672.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025672.step3.timeout-reversal.json`
  - **TC-025673** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025673.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025673.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025673.step2.completion.json`
  - **TC-025674** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025674.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025674.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025674.step2.completion.json`
  - **TC-025675** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025675.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025675.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025675.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025675.step3.totals.json`
  - **TC-025676** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025676.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025676.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025676.step2.totals.json`
  - **TC-025677** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025677.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025677.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025677.step2.completion.json`
  - **TC-025678** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-025678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025678.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025701** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025701.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025702** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025702.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025703** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025703.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025703.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025703.step2.completion.json`
  - **TC-025704** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025704.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025704.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025704.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025704.step3.reversal.json`
  - **TC-025705** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025705.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025705.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025705.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025705.step3.timeout-reversal.json`
  - **TC-025706** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025706.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025706.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025706.step2.completion.json`
  - **TC-025707** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025707.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025707.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025707.step2.completion.json`
  - **TC-025708** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025708.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025708.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025708.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025708.step3.totals.json`
  - **TC-025709** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025709.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025709.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025709.step2.totals.json`
  - **TC-025710** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025710.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025710.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025710.step2.completion.json`
  - **TC-025711** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-025711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025711.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025629** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025629.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025630** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025630.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025631** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025631.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025631.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025631.step2.completion.json`
  - **TC-025632** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025632.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025632.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025632.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025632.step3.reversal.json`
  - **TC-025633** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025633.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025633.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025633.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025633.step3.timeout-reversal.json`
  - **TC-025634** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025634.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025634.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025634.step2.completion.json`
  - **TC-025635** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025635.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025635.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025635.step2.completion.json`
  - **TC-025636** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025636.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025636.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025636.step2.completion.json`
  - **TC-025637** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025637.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025637.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025637.step2.completion.json`
  - **TC-025638** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025638.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025638.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025638.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025638.step3.totals.json`
  - **TC-025639** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025639.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025639.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025639.step2.totals.json`
  - **TC-025640** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025640.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025641** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip — TC-025641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025641.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025641.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025641.step2.completion.json`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025643** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025643.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025644** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025644.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025645** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025645.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025645.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025645.step2.completion.json`
  - **TC-025646** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025646.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025646.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025646.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025646.step3.reversal.json`
  - **TC-025647** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025647.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025647.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025647.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025647.step3.timeout-reversal.json`
  - **TC-025648** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025648.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025648.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025648.step2.completion.json`
  - **TC-025649** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025649.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025649.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025649.step2.completion.json`
  - **TC-025650** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025650.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025650.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025650.step2.completion.json`
  - **TC-025651** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025651.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025651.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025651.step2.completion.json`
  - **TC-025652** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025652.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025652.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025652.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025652.step3.totals.json`
  - **TC-025653** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025653.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025653.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025653.step2.totals.json`
  - **TC-025654** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025654.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025655** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-025655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025655.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025655.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025655.step2.completion.json`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025690** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025690.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025691** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025691.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025692** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025692.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025692.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025692.step2.completion.json`
  - **TC-025693** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025693.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025693.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025693.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025693.step3.reversal.json`
  - **TC-025694** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025694.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025694.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025694.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025694.step3.timeout-reversal.json`
  - **TC-025695** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025695.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025695.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025695.step2.completion.json`
  - **TC-025696** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025696.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025696.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025696.step2.completion.json`
  - **TC-025697** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025697.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025697.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025697.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025697.step3.totals.json`
  - **TC-025698** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025698.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025698.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025698.step2.totals.json`
  - **TC-025699** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025699.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025699.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025699.step2.completion.json`
  - **TC-025700** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback — TC-025700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025700.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025657** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025657.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025658** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025658.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025659** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025659.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025659.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025659.step2.completion.json`
  - **TC-025660** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025660.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025660.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025660.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025660.step3.reversal.json`
  - **TC-025661** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025661.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025661.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025661.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025661.step3.timeout-reversal.json`
  - **TC-025662** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025662.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025662.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025662.step2.completion.json`
  - **TC-025663** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025663.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025663.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025663.step2.completion.json`
  - **TC-025664** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025664.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025664.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025664.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025664.step3.totals.json`
  - **TC-025665** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025665.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025665.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025665.step2.totals.json`
  - **TC-025666** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe — TC-025666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025666.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025666.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025666.step2.completion.json`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025679** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025679.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025680** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025680.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025681** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025681.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025681.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025681.step2.completion.json`
  - **TC-025682** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025682.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025682.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025682.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025682.step3.reversal.json`
  - **TC-025683** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025683.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025683.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025683.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025683.step3.timeout-reversal.json`
  - **TC-025684** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025684.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025684.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025684.step2.completion.json`
  - **TC-025685** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025685.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025685.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025685.step2.completion.json`
  - **TC-025686** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025686.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025686.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025686.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025686.step3.totals.json`
  - **TC-025687** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025687.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025687.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025687.step2.totals.json`
  - **TC-025688** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025688.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025688.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025688.step2.completion.json`
  - **TC-025689** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed — TC-025689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025689.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025712** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025712.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025713** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025713.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025714** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025714.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-025714.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-025714.step2.completion.json`
  - **TC-025715** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025715.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-025715.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-025715.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025715.step3.totals.json`
  - **TC-025716** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025716.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-025716.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025716.step2.totals.json`
  - **TC-025717** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025717.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-025717.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-025717.step2.completion.json`
  - **TC-025718** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025718.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025719** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025719.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025720** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025720.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025721** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025721.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025722** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025722.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025723** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025723.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025724** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025724.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025725** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-025725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025725.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025618** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025618.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025619** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025619.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025620** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025620.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025620.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-025620.step2.moto-reversal.json`
  - **TC-025621** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025621.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025621.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025621.step2.timeout-reversal.json`
  - **TC-025622** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025622.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025622.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025622.step2.timeout-reversal.json`
  - **TC-025623** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025623.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025623.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025623.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025623.step3.moto-purchase.json`
  - **TC-025624** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025624.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025624.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-025624.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025624.step3.totals.json`
  - **TC-025625** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025625.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025625.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025625.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025625.step3.totals.json`
  - **TC-025626** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025626.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-025626.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025626.step2.totals.json`
  - **TC-025627** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025627.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025628** — BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-025628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025628.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025492** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025492.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025493** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025493.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025495** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025495.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025496** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025496.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025497** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025497.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025499** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025499.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025500** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025500.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025504** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025504.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025505** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025505.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025506** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025507** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025507.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025507.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025507.step2.reversal.json`
  - **TC-025508** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025508.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025508.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025508.step2.timeout-reversal.json`
  - **TC-025509** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025509.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025509.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025509.step2.void.json`
  - **TC-025510** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025510.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025510.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025510.step2.timeout-reversal.json`
  - **TC-025511** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025511.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025511.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025511.step2.split-tender.json`
  - **TC-025512** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025512.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025512.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025512.step2.timeout-reversal.json`
  - **TC-025513** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025513.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025513.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025513.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025513.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025513.step4.timeout-reversal.json`
  - **TC-025514** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025514.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025514.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025514.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025514.step3.totals.json`
  - **TC-025515** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025515.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025515.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025515.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025515.step3.totals.json`
  - **TC-025516** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025516.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025516.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025516.step2.totals.json`
  - **TC-025519** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025519.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025520** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025520.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025522** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-025522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025522.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025586** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025586.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025587** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025587.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025589** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025589.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025590** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025590.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025591** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025591.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025593** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025593.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025594** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025594.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025598** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025598.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025599** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025599.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025600** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025600.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025601** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025601.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025602** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025602.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025602.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025602.step2.reversal.json`
  - **TC-025603** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025603.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025603.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025603.step2.timeout-reversal.json`
  - **TC-025604** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025604.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025604.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025604.step2.void.json`
  - **TC-025605** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025605.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025605.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025605.step2.timeout-reversal.json`
  - **TC-025606** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025606.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025606.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025606.step2.split-tender.json`
  - **TC-025607** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025607.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025607.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025607.step2.timeout-reversal.json`
  - **TC-025608** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025608.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025608.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025608.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025608.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025608.step4.timeout-reversal.json`
  - **TC-025609** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025609.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025609.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025609.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025609.step3.totals.json`
  - **TC-025610** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025610.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025610.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025610.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025610.step3.totals.json`
  - **TC-025611** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025611.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025611.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025611.step2.totals.json`
  - **TC-025614** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025614.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025615** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025615.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025617** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-025617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025617.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025391** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025391.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025392** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025392.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025394** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025394.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025395** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025395.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025396** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025396.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025398** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025398.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025399** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025399.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025403** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025403.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025404** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025404.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025405** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025405.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025406** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025406.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025408** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025408.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025408.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025408.step2.reversal.json`
  - **TC-025409** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025409.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025409.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025409.step2.timeout-reversal.json`
  - **TC-025410** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025410.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025410.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025410.step2.void.json`
  - **TC-025411** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025411.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025411.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025411.step2.timeout-reversal.json`
  - **TC-025412** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025412.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025412.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025412.step2.split-tender.json`
  - **TC-025413** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025413.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025413.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025413.step2.timeout-reversal.json`
  - **TC-025414** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025414.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025414.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025414.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025414.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025414.step4.timeout-reversal.json`
  - **TC-025415** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025415.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025415.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025415.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025415.step3.totals.json`
  - **TC-025416** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025416.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025416.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025416.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025416.step3.totals.json`
  - **TC-025417** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025417.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025417.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025417.step2.totals.json`
  - **TC-025421** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025421.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025423** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025423.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025796** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025796.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025798** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-025798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025798.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025424** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025424.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025425** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025425.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025427** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025427.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025428** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025428.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025429** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025429.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025431** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025431.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025432** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025432.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025436** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025436.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025437** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025437.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025438** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025438.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025440** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025440.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025440.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025440.step2.reversal.json`
  - **TC-025441** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025441.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025441.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025441.step2.timeout-reversal.json`
  - **TC-025442** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025442.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025442.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025442.step2.void.json`
  - **TC-025443** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025443.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025443.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025443.step2.timeout-reversal.json`
  - **TC-025444** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025444.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025444.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025444.step2.split-tender.json`
  - **TC-025445** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025445.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025445.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025445.step2.timeout-reversal.json`
  - **TC-025446** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025446.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025446.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025446.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025446.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025446.step4.timeout-reversal.json`
  - **TC-025447** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025447.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025447.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025447.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025447.step3.totals.json`
  - **TC-025448** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025448.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025448.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025448.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025448.step3.totals.json`
  - **TC-025449** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025449.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025449.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025449.step2.totals.json`
  - **TC-025453** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025453.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025455** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025455.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025795** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-025795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025795.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025555** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025555.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025556** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025556.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025558** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025558.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025559** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025559.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025560** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025560.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025562** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025562.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025563** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025563.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025567** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025567.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025568** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025568.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025569** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025569.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025570** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025570.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025570.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025570.step2.reversal.json`
  - **TC-025571** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025571.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025571.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025571.step2.timeout-reversal.json`
  - **TC-025572** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025572.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025572.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025572.step2.void.json`
  - **TC-025573** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025573.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025573.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025573.step2.timeout-reversal.json`
  - **TC-025574** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025574.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025574.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025574.step2.split-tender.json`
  - **TC-025575** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025575.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025575.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025575.step2.timeout-reversal.json`
  - **TC-025576** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025576.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025576.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025576.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025576.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025576.step4.timeout-reversal.json`
  - **TC-025577** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025577.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025577.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025577.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025577.step3.totals.json`
  - **TC-025578** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025578.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025578.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025578.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025578.step3.totals.json`
  - **TC-025579** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025579.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025579.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025579.step2.totals.json`
  - **TC-025582** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025582.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025583** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025583.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025585** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback — TC-025585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025585.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025456** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025456.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025457** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025457.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025459** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025459.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025460** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025460.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025461** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025461.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025463** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025463.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025464** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025464.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025468** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025468.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025469** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025469.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025470** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025470.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025471** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025471.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025472** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025472.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025473** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025473.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025474** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025474.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025474.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025474.step2.reversal.json`
  - **TC-025475** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025475.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025475.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025475.step2.timeout-reversal.json`
  - **TC-025476** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025476.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025476.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025476.step2.void.json`
  - **TC-025477** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025477.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025477.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025477.step2.timeout-reversal.json`
  - **TC-025478** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025478.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025478.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025478.step2.split-tender.json`
  - **TC-025479** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025479.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025479.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025479.step2.timeout-reversal.json`
  - **TC-025480** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025480.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025480.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025480.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025480.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025480.step4.timeout-reversal.json`
  - **TC-025481** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025481.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025481.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025481.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025481.step3.totals.json`
  - **TC-025482** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025482.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025482.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025482.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025482.step3.totals.json`
  - **TC-025483** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025483.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025483.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025483.step2.totals.json`
  - **TC-025487** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025487.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025489** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025489.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025490** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025490.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025491** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-025491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025491.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025523** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025523.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025524** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025524.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025526** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025526.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025527** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025527.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025528** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025528.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025530** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025530.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025531** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025531.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025535** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025535.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025536** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025536.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025537** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025537.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025538** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025538.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025539** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025539.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025539.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025539.step2.reversal.json`
  - **TC-025540** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025540.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025540.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025540.step2.timeout-reversal.json`
  - **TC-025541** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025541.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025541.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025541.step2.void.json`
  - **TC-025542** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025542.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025542.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025542.step2.timeout-reversal.json`
  - **TC-025543** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025543.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025543.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025543.step2.split-tender.json`
  - **TC-025544** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025544.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025544.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025544.step2.timeout-reversal.json`
  - **TC-025545** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025545.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025545.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025545.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025545.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025545.step4.timeout-reversal.json`
  - **TC-025546** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025546.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025546.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025546.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025546.step3.totals.json`
  - **TC-025547** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025547.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025547.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025547.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025547.step3.totals.json`
  - **TC-025548** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025548.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025548.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025548.step2.totals.json`
  - **TC-025551** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025551.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025552** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025552.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025554** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-025554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025554.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025746** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-025746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025746.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025747** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-025747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025747.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025748** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-025748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025748.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025748.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025748.step2.void-return.json`
  - **TC-025749** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-025749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025749.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025749.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025749.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025749.step3.totals.json`
  - **TC-025750** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-025750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025750.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025750.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025750.step2.totals.json`
  - **TC-025751** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-025751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025751.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025764** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-025764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025764.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025765** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-025765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025765.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025766** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-025766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025766.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025766.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025766.step2.void-return.json`
  - **TC-025767** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-025767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025767.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025767.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025767.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025767.step3.totals.json`
  - **TC-025768** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-025768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025768.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025768.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025768.step2.totals.json`
  - **TC-025769** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-025769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025769.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025726** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025726.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025727** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025727.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025728** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025728.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025728.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025728.step2.void-return.json`
  - **TC-025729** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025729.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025729.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025729.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025729.step3.totals.json`
  - **TC-025730** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025730.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025730.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025730.step2.totals.json`
  - **TC-025731** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025731.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025793** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025793.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-025794** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025794.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-025797** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-025797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025797.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025733** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-025733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025733.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025734** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-025734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025734.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025735** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-025735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025735.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025735.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025735.step2.void-return.json`
  - **TC-025736** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-025736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025736.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025736.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025736.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025736.step3.totals.json`
  - **TC-025737** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-025737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025737.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025737.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025737.step2.totals.json`
  - **TC-025738** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-025738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025738.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025758** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback — TC-025758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025758.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025759** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback — TC-025759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025759.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025760** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback — TC-025760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025760.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025760.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025760.step2.void-return.json`
  - **TC-025761** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback — TC-025761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025761.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025761.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025761.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025761.step3.totals.json`
  - **TC-025762** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback — TC-025762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025762.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025762.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025762.step2.totals.json`
  - **TC-025763** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback — TC-025763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025763.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025740** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-025740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025740.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025741** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-025741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025741.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025742** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-025742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025742.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025742.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025742.step2.void-return.json`
  - **TC-025743** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-025743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025743.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025743.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025743.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025743.step3.totals.json`
  - **TC-025744** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-025744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025744.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025744.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025744.step2.totals.json`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025752** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed — TC-025752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025752.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025753** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed — TC-025753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025753.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025754** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed — TC-025754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025754.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025754.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025754.step2.void-return.json`
  - **TC-025755** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed — TC-025755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025755.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025755.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025755.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025755.step3.totals.json`
  - **TC-025756** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed — TC-025756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025756.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025756.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025756.step2.totals.json`
  - **TC-025757** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed — TC-025757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025757.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
