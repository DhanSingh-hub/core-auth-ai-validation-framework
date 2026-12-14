# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-f677311b0f` · Filter `full-atl105` · Selection `{"network": ["CITI"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:55:49.630101+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:55:51.244464+00:00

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
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010683 |  | PASS | test_data/TD-TC-010683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010684 |  | PASS | test_data/TD-TC-010684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010685 |  | PASS | step 1: test_data/TD-TC-010685.step1.account-verification.json; step 2: test_data/TD-TC-010685.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010686 |  | PASS | test_data/TD-TC-010686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010695 |  | PASS | test_data/TD-TC-010695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010696 |  | PASS | test_data/TD-TC-010696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010697 |  | PASS | step 1: test_data/TD-TC-010697.step1.account-verification.json; step 2: test_data/TD-TC-010697.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-010698 |  | PASS | test_data/TD-TC-010698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-010691 |  | PASS | test_data/TD-TC-010691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-010692 |  | PASS | test_data/TD-TC-010692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-010693 |  | PASS | step 1: test_data/TD-TC-010693.step1.account-verification.json; step 2: test_data/TD-TC-010693.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-010694 |  | PASS | test_data/TD-TC-010694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010677 |  | PASS | test_data/TD-TC-010677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010678 |  | PASS | test_data/TD-TC-010678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010679 |  | PASS | step 1: test_data/TD-TC-010679.step1.account-verification.json; step 2: test_data/TD-TC-010679.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010680 |  | PASS | test_data/TD-TC-010680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010681 |  | PASS | test_data/TD-TC-010681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-010682 |  | PASS | test_data/TD-TC-010682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010687 |  | PASS | test_data/TD-TC-010687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010688 |  | PASS | test_data/TD-TC-010688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010689 |  | PASS | step 1: test_data/TD-TC-010689.step1.account-verification.json; step 2: test_data/TD-TC-010689.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-010690 |  | PASS | test_data/TD-TC-010690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010575 |  | PASS | test_data/TD-TC-010575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010576 |  | PASS | test_data/TD-TC-010576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010577 |  | PASS | step 1: test_data/TD-TC-010577.step1.auth-only.json; step 2: test_data/TD-TC-010577.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010578 |  | PASS | step 1: test_data/TD-TC-010578.step1.auth-only.json; step 2: test_data/TD-TC-010578.step2.completion.json; step 3: test_data/TD-TC-010578.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010579 |  | PASS | step 1: test_data/TD-TC-010579.step1.auth-only.json; step 2: test_data/TD-TC-010579.step2.completion.json; step 3: test_data/TD-TC-010579.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010580 |  | PASS | step 1: test_data/TD-TC-010580.step1.auth-only.json; step 2: test_data/TD-TC-010580.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010581 |  | PASS | step 1: test_data/TD-TC-010581.step1.auth-only.json; step 2: test_data/TD-TC-010581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010582 |  | PASS | step 1: test_data/TD-TC-010582.step1.auth-only.json; step 2: test_data/TD-TC-010582.step2.completion.json; step 3: test_data/TD-TC-010582.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010583 |  | PASS | step 1: test_data/TD-TC-010583.step1.auth-only.json; step 2: test_data/TD-TC-010583.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010584 |  | PASS | step 1: test_data/TD-TC-010584.step1.auth-only.json; step 2: test_data/TD-TC-010584.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010585 |  | PASS | test_data/TD-TC-010585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010608 |  | PASS | test_data/TD-TC-010608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010609 |  | PASS | test_data/TD-TC-010609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010610 |  | PASS | step 1: test_data/TD-TC-010610.step1.auth-only.json; step 2: test_data/TD-TC-010610.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010611 |  | PASS | step 1: test_data/TD-TC-010611.step1.auth-only.json; step 2: test_data/TD-TC-010611.step2.completion.json; step 3: test_data/TD-TC-010611.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010612 |  | PASS | step 1: test_data/TD-TC-010612.step1.auth-only.json; step 2: test_data/TD-TC-010612.step2.completion.json; step 3: test_data/TD-TC-010612.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010613 |  | PASS | step 1: test_data/TD-TC-010613.step1.auth-only.json; step 2: test_data/TD-TC-010613.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010614 |  | PASS | step 1: test_data/TD-TC-010614.step1.auth-only.json; step 2: test_data/TD-TC-010614.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010615 |  | PASS | step 1: test_data/TD-TC-010615.step1.auth-only.json; step 2: test_data/TD-TC-010615.step2.completion.json; step 3: test_data/TD-TC-010615.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010616 |  | PASS | step 1: test_data/TD-TC-010616.step1.auth-only.json; step 2: test_data/TD-TC-010616.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010617 |  | PASS | step 1: test_data/TD-TC-010617.step1.auth-only.json; step 2: test_data/TD-TC-010617.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010618 |  | PASS | test_data/TD-TC-010618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010536 |  | PASS | test_data/TD-TC-010536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010537 |  | PASS | test_data/TD-TC-010537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010538 |  | PASS | step 1: test_data/TD-TC-010538.step1.auth-only.json; step 2: test_data/TD-TC-010538.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010539 |  | PASS | step 1: test_data/TD-TC-010539.step1.auth-only.json; step 2: test_data/TD-TC-010539.step2.completion.json; step 3: test_data/TD-TC-010539.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010540 |  | PASS | step 1: test_data/TD-TC-010540.step1.auth-only.json; step 2: test_data/TD-TC-010540.step2.completion.json; step 3: test_data/TD-TC-010540.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010541 |  | PASS | step 1: test_data/TD-TC-010541.step1.auth-only.json; step 2: test_data/TD-TC-010541.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010542 |  | PASS | step 1: test_data/TD-TC-010542.step1.auth-only.json; step 2: test_data/TD-TC-010542.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010543 |  | PASS | step 1: test_data/TD-TC-010543.step1.auth-only.json; step 2: test_data/TD-TC-010543.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010544 |  | PASS | step 1: test_data/TD-TC-010544.step1.auth-only.json; step 2: test_data/TD-TC-010544.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010545 |  | PASS | step 1: test_data/TD-TC-010545.step1.auth-only.json; step 2: test_data/TD-TC-010545.step2.completion.json; step 3: test_data/TD-TC-010545.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010546 |  | PASS | step 1: test_data/TD-TC-010546.step1.auth-only.json; step 2: test_data/TD-TC-010546.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010547 |  | PASS | test_data/TD-TC-010547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-010548 |  | PASS | step 1: test_data/TD-TC-010548.step1.auth-only.json; step 2: test_data/TD-TC-010548.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010550 |  | PASS | test_data/TD-TC-010550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010551 |  | PASS | test_data/TD-TC-010551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010552 |  | PASS | step 1: test_data/TD-TC-010552.step1.auth-only.json; step 2: test_data/TD-TC-010552.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010553 |  | PASS | step 1: test_data/TD-TC-010553.step1.auth-only.json; step 2: test_data/TD-TC-010553.step2.completion.json; step 3: test_data/TD-TC-010553.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010554 |  | PASS | step 1: test_data/TD-TC-010554.step1.auth-only.json; step 2: test_data/TD-TC-010554.step2.completion.json; step 3: test_data/TD-TC-010554.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010555 |  | PASS | step 1: test_data/TD-TC-010555.step1.auth-only.json; step 2: test_data/TD-TC-010555.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010556 |  | PASS | step 1: test_data/TD-TC-010556.step1.auth-only.json; step 2: test_data/TD-TC-010556.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010557 |  | PASS | step 1: test_data/TD-TC-010557.step1.auth-only.json; step 2: test_data/TD-TC-010557.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010558 |  | PASS | step 1: test_data/TD-TC-010558.step1.auth-only.json; step 2: test_data/TD-TC-010558.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010559 |  | PASS | step 1: test_data/TD-TC-010559.step1.auth-only.json; step 2: test_data/TD-TC-010559.step2.completion.json; step 3: test_data/TD-TC-010559.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010560 |  | PASS | step 1: test_data/TD-TC-010560.step1.auth-only.json; step 2: test_data/TD-TC-010560.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010561 |  | PASS | test_data/TD-TC-010561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-010562 |  | PASS | step 1: test_data/TD-TC-010562.step1.auth-only.json; step 2: test_data/TD-TC-010562.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010597 |  | PASS | test_data/TD-TC-010597.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010598 |  | PASS | test_data/TD-TC-010598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010599 |  | PASS | step 1: test_data/TD-TC-010599.step1.auth-only.json; step 2: test_data/TD-TC-010599.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010600 |  | PASS | step 1: test_data/TD-TC-010600.step1.auth-only.json; step 2: test_data/TD-TC-010600.step2.completion.json; step 3: test_data/TD-TC-010600.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010601 |  | PASS | step 1: test_data/TD-TC-010601.step1.auth-only.json; step 2: test_data/TD-TC-010601.step2.completion.json; step 3: test_data/TD-TC-010601.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010602 |  | PASS | step 1: test_data/TD-TC-010602.step1.auth-only.json; step 2: test_data/TD-TC-010602.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010603 |  | PASS | step 1: test_data/TD-TC-010603.step1.auth-only.json; step 2: test_data/TD-TC-010603.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010604 |  | PASS | step 1: test_data/TD-TC-010604.step1.auth-only.json; step 2: test_data/TD-TC-010604.step2.completion.json; step 3: test_data/TD-TC-010604.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010605 |  | PASS | step 1: test_data/TD-TC-010605.step1.auth-only.json; step 2: test_data/TD-TC-010605.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010606 |  | PASS | step 1: test_data/TD-TC-010606.step1.auth-only.json; step 2: test_data/TD-TC-010606.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-010607 |  | PASS | test_data/TD-TC-010607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010564 |  | PASS | test_data/TD-TC-010564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010565 |  | PASS | test_data/TD-TC-010565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010566 |  | PASS | step 1: test_data/TD-TC-010566.step1.auth-only.json; step 2: test_data/TD-TC-010566.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010567 |  | PASS | step 1: test_data/TD-TC-010567.step1.auth-only.json; step 2: test_data/TD-TC-010567.step2.completion.json; step 3: test_data/TD-TC-010567.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010568 |  | PASS | step 1: test_data/TD-TC-010568.step1.auth-only.json; step 2: test_data/TD-TC-010568.step2.completion.json; step 3: test_data/TD-TC-010568.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010569 |  | PASS | step 1: test_data/TD-TC-010569.step1.auth-only.json; step 2: test_data/TD-TC-010569.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010570 |  | PASS | step 1: test_data/TD-TC-010570.step1.auth-only.json; step 2: test_data/TD-TC-010570.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010571 |  | PASS | step 1: test_data/TD-TC-010571.step1.auth-only.json; step 2: test_data/TD-TC-010571.step2.completion.json; step 3: test_data/TD-TC-010571.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010572 |  | PASS | step 1: test_data/TD-TC-010572.step1.auth-only.json; step 2: test_data/TD-TC-010572.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010573 |  | PASS | step 1: test_data/TD-TC-010573.step1.auth-only.json; step 2: test_data/TD-TC-010573.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010586 |  | PASS | test_data/TD-TC-010586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010587 |  | PASS | test_data/TD-TC-010587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010588 |  | PASS | step 1: test_data/TD-TC-010588.step1.auth-only.json; step 2: test_data/TD-TC-010588.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010589 |  | PASS | step 1: test_data/TD-TC-010589.step1.auth-only.json; step 2: test_data/TD-TC-010589.step2.completion.json; step 3: test_data/TD-TC-010589.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010590 |  | PASS | step 1: test_data/TD-TC-010590.step1.auth-only.json; step 2: test_data/TD-TC-010590.step2.completion.json; step 3: test_data/TD-TC-010590.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010591 |  | PASS | step 1: test_data/TD-TC-010591.step1.auth-only.json; step 2: test_data/TD-TC-010591.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010592 |  | PASS | step 1: test_data/TD-TC-010592.step1.auth-only.json; step 2: test_data/TD-TC-010592.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010593 |  | PASS | step 1: test_data/TD-TC-010593.step1.auth-only.json; step 2: test_data/TD-TC-010593.step2.completion.json; step 3: test_data/TD-TC-010593.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010594 |  | PASS | step 1: test_data/TD-TC-010594.step1.auth-only.json; step 2: test_data/TD-TC-010594.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010595 |  | PASS | step 1: test_data/TD-TC-010595.step1.auth-only.json; step 2: test_data/TD-TC-010595.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL | business_scenario | request | TC-010596 |  | PASS | test_data/TD-TC-010596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010619 |  | PASS | test_data/TD-TC-010619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010620 |  | PASS | test_data/TD-TC-010620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010621 |  | PASS | step 1: test_data/TD-TC-010621.step1.moto-auth-only.json; step 2: test_data/TD-TC-010621.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010622 |  | PASS | step 1: test_data/TD-TC-010622.step1.moto-auth-only.json; step 2: test_data/TD-TC-010622.step2.completion.json; step 3: test_data/TD-TC-010622.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010623 |  | PASS | step 1: test_data/TD-TC-010623.step1.moto-auth-only.json; step 2: test_data/TD-TC-010623.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010624 |  | PASS | step 1: test_data/TD-TC-010624.step1.moto-auth-only.json; step 2: test_data/TD-TC-010624.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010625 |  | PASS | test_data/TD-TC-010625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010626 |  | PASS | test_data/TD-TC-010626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010627 |  | PASS | test_data/TD-TC-010627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010628 |  | PASS | test_data/TD-TC-010628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010629 |  | PASS | test_data/TD-TC-010629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010630 |  | PASS | test_data/TD-TC-010630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010631 |  | PASS | test_data/TD-TC-010631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-010632 |  | PASS | test_data/TD-TC-010632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010525 |  | PASS | test_data/TD-TC-010525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010526 |  | PASS | test_data/TD-TC-010526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010527 |  | PASS | step 1: test_data/TD-TC-010527.step1.moto-purchase.json; step 2: test_data/TD-TC-010527.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010528 |  | PASS | step 1: test_data/TD-TC-010528.step1.moto-purchase.json; step 2: test_data/TD-TC-010528.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010529 |  | PASS | step 1: test_data/TD-TC-010529.step1.moto-purchase.json; step 2: test_data/TD-TC-010529.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010530 |  | PASS | step 1: test_data/TD-TC-010530.step1.moto-purchase.json; step 2: test_data/TD-TC-010530.step2.timeout-reversal.json; step 3: test_data/TD-TC-010530.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010531 |  | PASS | step 1: test_data/TD-TC-010531.step1.moto-purchase.json; step 2: test_data/TD-TC-010531.step2.moto-reversal.json; step 3: test_data/TD-TC-010531.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010532 |  | PASS | step 1: test_data/TD-TC-010532.step1.moto-purchase.json; step 2: test_data/TD-TC-010532.step2.timeout-reversal.json; step 3: test_data/TD-TC-010532.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010533 |  | PASS | step 1: test_data/TD-TC-010533.step1.moto-purchase.json; step 2: test_data/TD-TC-010533.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010534 |  | PASS | test_data/TD-TC-010534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-010535 |  | PASS | test_data/TD-TC-010535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010399 |  | PASS | test_data/TD-TC-010399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010400 |  | PASS | test_data/TD-TC-010400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010402 |  | PASS | test_data/TD-TC-010402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010403 |  | PASS | test_data/TD-TC-010403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010404 |  | PASS | test_data/TD-TC-010404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010406 |  | PASS | test_data/TD-TC-010406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010407 |  | PASS | test_data/TD-TC-010407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010411 |  | PASS | test_data/TD-TC-010411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010412 |  | PASS | test_data/TD-TC-010412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010413 |  | PASS | test_data/TD-TC-010413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010414 |  | PASS | step 1: test_data/TD-TC-010414.step1.purchase.json; step 2: test_data/TD-TC-010414.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010415 |  | PASS | step 1: test_data/TD-TC-010415.step1.purchase.json; step 2: test_data/TD-TC-010415.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010416 |  | PASS | step 1: test_data/TD-TC-010416.step1.purchase.json; step 2: test_data/TD-TC-010416.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010417 |  | PASS | step 1: test_data/TD-TC-010417.step1.purchase.json; step 2: test_data/TD-TC-010417.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010418 |  | PASS | step 1: test_data/TD-TC-010418.step1.purchase.json; step 2: test_data/TD-TC-010418.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010419 |  | PASS | step 1: test_data/TD-TC-010419.step1.purchase.json; step 2: test_data/TD-TC-010419.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010420 |  | PASS | step 1: test_data/TD-TC-010420.step1.purchase.json; step 2: test_data/TD-TC-010420.step2.timeout-reversal.json; step 3: test_data/TD-TC-010420.step3.timeout-reversal.json; step 4: test_data/TD-TC-010420.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010421 |  | PASS | step 1: test_data/TD-TC-010421.step1.purchase.json; step 2: test_data/TD-TC-010421.step2.reversal.json; step 3: test_data/TD-TC-010421.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010422 |  | PASS | step 1: test_data/TD-TC-010422.step1.purchase.json; step 2: test_data/TD-TC-010422.step2.timeout-reversal.json; step 3: test_data/TD-TC-010422.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010423 |  | PASS | step 1: test_data/TD-TC-010423.step1.purchase.json; step 2: test_data/TD-TC-010423.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010426 |  | PASS | test_data/TD-TC-010426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010427 |  | PASS | test_data/TD-TC-010427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010429 |  | PASS | test_data/TD-TC-010429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010493 |  | PASS | test_data/TD-TC-010493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010494 |  | PASS | test_data/TD-TC-010494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010496 |  | PASS | test_data/TD-TC-010496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010497 |  | PASS | test_data/TD-TC-010497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010498 |  | PASS | test_data/TD-TC-010498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010500 |  | PASS | test_data/TD-TC-010500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010501 |  | PASS | test_data/TD-TC-010501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010505 |  | PASS | test_data/TD-TC-010505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010506 |  | PASS | test_data/TD-TC-010506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010507 |  | PASS | test_data/TD-TC-010507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010508 |  | PASS | test_data/TD-TC-010508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010509 |  | PASS | step 1: test_data/TD-TC-010509.step1.purchase.json; step 2: test_data/TD-TC-010509.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010510 |  | PASS | step 1: test_data/TD-TC-010510.step1.purchase.json; step 2: test_data/TD-TC-010510.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010511 |  | PASS | step 1: test_data/TD-TC-010511.step1.purchase.json; step 2: test_data/TD-TC-010511.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010512 |  | PASS | step 1: test_data/TD-TC-010512.step1.purchase.json; step 2: test_data/TD-TC-010512.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010513 |  | PASS | step 1: test_data/TD-TC-010513.step1.purchase.json; step 2: test_data/TD-TC-010513.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010514 |  | PASS | step 1: test_data/TD-TC-010514.step1.purchase.json; step 2: test_data/TD-TC-010514.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010515 |  | PASS | step 1: test_data/TD-TC-010515.step1.purchase.json; step 2: test_data/TD-TC-010515.step2.timeout-reversal.json; step 3: test_data/TD-TC-010515.step3.timeout-reversal.json; step 4: test_data/TD-TC-010515.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010516 |  | PASS | step 1: test_data/TD-TC-010516.step1.purchase.json; step 2: test_data/TD-TC-010516.step2.reversal.json; step 3: test_data/TD-TC-010516.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010517 |  | PASS | step 1: test_data/TD-TC-010517.step1.purchase.json; step 2: test_data/TD-TC-010517.step2.timeout-reversal.json; step 3: test_data/TD-TC-010517.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010518 |  | PASS | step 1: test_data/TD-TC-010518.step1.purchase.json; step 2: test_data/TD-TC-010518.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010521 |  | PASS | test_data/TD-TC-010521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010522 |  | PASS | test_data/TD-TC-010522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010524 |  | PASS | test_data/TD-TC-010524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010298 |  | PASS | test_data/TD-TC-010298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010299 |  | PASS | test_data/TD-TC-010299.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010301 |  | PASS | test_data/TD-TC-010301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010302 |  | PASS | test_data/TD-TC-010302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010303 |  | PASS | test_data/TD-TC-010303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010305 |  | PASS | test_data/TD-TC-010305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010306 |  | PASS | test_data/TD-TC-010306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010310 |  | PASS | test_data/TD-TC-010310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010311 |  | PASS | test_data/TD-TC-010311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010312 |  | PASS | test_data/TD-TC-010312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010313 |  | PASS | test_data/TD-TC-010313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010315 |  | PASS | step 1: test_data/TD-TC-010315.step1.purchase.json; step 2: test_data/TD-TC-010315.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010316 |  | PASS | step 1: test_data/TD-TC-010316.step1.purchase.json; step 2: test_data/TD-TC-010316.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010317 |  | PASS | step 1: test_data/TD-TC-010317.step1.purchase.json; step 2: test_data/TD-TC-010317.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010318 |  | PASS | step 1: test_data/TD-TC-010318.step1.purchase.json; step 2: test_data/TD-TC-010318.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010319 |  | PASS | step 1: test_data/TD-TC-010319.step1.purchase.json; step 2: test_data/TD-TC-010319.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010320 |  | PASS | step 1: test_data/TD-TC-010320.step1.purchase.json; step 2: test_data/TD-TC-010320.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010321 |  | PASS | step 1: test_data/TD-TC-010321.step1.purchase.json; step 2: test_data/TD-TC-010321.step2.timeout-reversal.json; step 3: test_data/TD-TC-010321.step3.timeout-reversal.json; step 4: test_data/TD-TC-010321.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010322 |  | PASS | step 1: test_data/TD-TC-010322.step1.purchase.json; step 2: test_data/TD-TC-010322.step2.reversal.json; step 3: test_data/TD-TC-010322.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010323 |  | PASS | step 1: test_data/TD-TC-010323.step1.purchase.json; step 2: test_data/TD-TC-010323.step2.timeout-reversal.json; step 3: test_data/TD-TC-010323.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010324 |  | PASS | step 1: test_data/TD-TC-010324.step1.purchase.json; step 2: test_data/TD-TC-010324.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010328 |  | PASS | test_data/TD-TC-010328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010330 |  | PASS | test_data/TD-TC-010330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010703 |  | PASS | test_data/TD-TC-010703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-010705 |  | PASS | test_data/TD-TC-010705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010331 |  | PASS | test_data/TD-TC-010331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010332 |  | PASS | test_data/TD-TC-010332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010334 |  | PASS | test_data/TD-TC-010334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010335 |  | PASS | test_data/TD-TC-010335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010336 |  | PASS | test_data/TD-TC-010336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010338 |  | PASS | test_data/TD-TC-010338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010339 |  | PASS | test_data/TD-TC-010339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010343 |  | PASS | test_data/TD-TC-010343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010344 |  | PASS | test_data/TD-TC-010344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010345 |  | PASS | test_data/TD-TC-010345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010347 |  | PASS | step 1: test_data/TD-TC-010347.step1.purchase.json; step 2: test_data/TD-TC-010347.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010348 |  | PASS | step 1: test_data/TD-TC-010348.step1.purchase.json; step 2: test_data/TD-TC-010348.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010349 |  | PASS | step 1: test_data/TD-TC-010349.step1.purchase.json; step 2: test_data/TD-TC-010349.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010350 |  | PASS | step 1: test_data/TD-TC-010350.step1.purchase.json; step 2: test_data/TD-TC-010350.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010351 |  | PASS | step 1: test_data/TD-TC-010351.step1.purchase.json; step 2: test_data/TD-TC-010351.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010352 |  | PASS | step 1: test_data/TD-TC-010352.step1.purchase.json; step 2: test_data/TD-TC-010352.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010353 |  | PASS | step 1: test_data/TD-TC-010353.step1.purchase.json; step 2: test_data/TD-TC-010353.step2.timeout-reversal.json; step 3: test_data/TD-TC-010353.step3.timeout-reversal.json; step 4: test_data/TD-TC-010353.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010354 |  | PASS | step 1: test_data/TD-TC-010354.step1.purchase.json; step 2: test_data/TD-TC-010354.step2.reversal.json; step 3: test_data/TD-TC-010354.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010355 |  | PASS | step 1: test_data/TD-TC-010355.step1.purchase.json; step 2: test_data/TD-TC-010355.step2.timeout-reversal.json; step 3: test_data/TD-TC-010355.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010356 |  | PASS | step 1: test_data/TD-TC-010356.step1.purchase.json; step 2: test_data/TD-TC-010356.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010360 |  | PASS | test_data/TD-TC-010360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010362 |  | PASS | test_data/TD-TC-010362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010702 |  | PASS | test_data/TD-TC-010702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010462 |  | PASS | test_data/TD-TC-010462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010463 |  | PASS | test_data/TD-TC-010463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010465 |  | PASS | test_data/TD-TC-010465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010466 |  | PASS | test_data/TD-TC-010466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010467 |  | PASS | test_data/TD-TC-010467.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010469 |  | PASS | test_data/TD-TC-010469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010470 |  | PASS | test_data/TD-TC-010470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010474 |  | PASS | test_data/TD-TC-010474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010475 |  | PASS | test_data/TD-TC-010475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010476 |  | PASS | test_data/TD-TC-010476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010477 |  | PASS | step 1: test_data/TD-TC-010477.step1.purchase.json; step 2: test_data/TD-TC-010477.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010478 |  | PASS | step 1: test_data/TD-TC-010478.step1.purchase.json; step 2: test_data/TD-TC-010478.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010479 |  | PASS | step 1: test_data/TD-TC-010479.step1.purchase.json; step 2: test_data/TD-TC-010479.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010480 |  | PASS | step 1: test_data/TD-TC-010480.step1.purchase.json; step 2: test_data/TD-TC-010480.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010481 |  | PASS | step 1: test_data/TD-TC-010481.step1.purchase.json; step 2: test_data/TD-TC-010481.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010482 |  | PASS | step 1: test_data/TD-TC-010482.step1.purchase.json; step 2: test_data/TD-TC-010482.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010483 |  | PASS | step 1: test_data/TD-TC-010483.step1.purchase.json; step 2: test_data/TD-TC-010483.step2.timeout-reversal.json; step 3: test_data/TD-TC-010483.step3.timeout-reversal.json; step 4: test_data/TD-TC-010483.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010484 |  | PASS | step 1: test_data/TD-TC-010484.step1.purchase.json; step 2: test_data/TD-TC-010484.step2.reversal.json; step 3: test_data/TD-TC-010484.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010485 |  | PASS | step 1: test_data/TD-TC-010485.step1.purchase.json; step 2: test_data/TD-TC-010485.step2.timeout-reversal.json; step 3: test_data/TD-TC-010485.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010486 |  | PASS | step 1: test_data/TD-TC-010486.step1.purchase.json; step 2: test_data/TD-TC-010486.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010489 |  | PASS | test_data/TD-TC-010489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010490 |  | PASS | test_data/TD-TC-010490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-010492 |  | PASS | test_data/TD-TC-010492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010363 |  | PASS | test_data/TD-TC-010363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010364 |  | PASS | test_data/TD-TC-010364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010366 |  | PASS | test_data/TD-TC-010366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010367 |  | PASS | test_data/TD-TC-010367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010368 |  | PASS | test_data/TD-TC-010368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010370 |  | PASS | test_data/TD-TC-010370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010371 |  | PASS | test_data/TD-TC-010371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010375 |  | PASS | test_data/TD-TC-010375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010376 |  | PASS | test_data/TD-TC-010376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010377 |  | PASS | test_data/TD-TC-010377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010378 |  | PASS | test_data/TD-TC-010378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010379 |  | PASS | test_data/TD-TC-010379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010380 |  | PASS | test_data/TD-TC-010380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010381 |  | PASS | step 1: test_data/TD-TC-010381.step1.purchase.json; step 2: test_data/TD-TC-010381.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010382 |  | PASS | step 1: test_data/TD-TC-010382.step1.purchase.json; step 2: test_data/TD-TC-010382.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010383 |  | PASS | step 1: test_data/TD-TC-010383.step1.purchase.json; step 2: test_data/TD-TC-010383.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010384 |  | PASS | step 1: test_data/TD-TC-010384.step1.purchase.json; step 2: test_data/TD-TC-010384.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010385 |  | PASS | step 1: test_data/TD-TC-010385.step1.purchase.json; step 2: test_data/TD-TC-010385.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010386 |  | PASS | step 1: test_data/TD-TC-010386.step1.purchase.json; step 2: test_data/TD-TC-010386.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010387 |  | PASS | step 1: test_data/TD-TC-010387.step1.purchase.json; step 2: test_data/TD-TC-010387.step2.timeout-reversal.json; step 3: test_data/TD-TC-010387.step3.timeout-reversal.json; step 4: test_data/TD-TC-010387.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010388 |  | PASS | step 1: test_data/TD-TC-010388.step1.purchase.json; step 2: test_data/TD-TC-010388.step2.reversal.json; step 3: test_data/TD-TC-010388.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010389 |  | PASS | step 1: test_data/TD-TC-010389.step1.purchase.json; step 2: test_data/TD-TC-010389.step2.timeout-reversal.json; step 3: test_data/TD-TC-010389.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010390 |  | PASS | step 1: test_data/TD-TC-010390.step1.purchase.json; step 2: test_data/TD-TC-010390.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010394 |  | PASS | test_data/TD-TC-010394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010396 |  | PASS | test_data/TD-TC-010396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010397 |  | PASS | test_data/TD-TC-010397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010398 |  | PASS | test_data/TD-TC-010398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010430 |  | PASS | test_data/TD-TC-010430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010431 |  | PASS | test_data/TD-TC-010431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010433 |  | PASS | test_data/TD-TC-010433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010434 |  | PASS | test_data/TD-TC-010434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010435 |  | PASS | test_data/TD-TC-010435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010437 |  | PASS | test_data/TD-TC-010437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010438 |  | PASS | test_data/TD-TC-010438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010442 |  | PASS | test_data/TD-TC-010442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010443 |  | PASS | test_data/TD-TC-010443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010444 |  | PASS | test_data/TD-TC-010444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010445 |  | PASS | test_data/TD-TC-010445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010446 |  | PASS | step 1: test_data/TD-TC-010446.step1.purchase.json; step 2: test_data/TD-TC-010446.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010447 |  | PASS | step 1: test_data/TD-TC-010447.step1.purchase.json; step 2: test_data/TD-TC-010447.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010448 |  | PASS | step 1: test_data/TD-TC-010448.step1.purchase.json; step 2: test_data/TD-TC-010448.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010449 |  | PASS | step 1: test_data/TD-TC-010449.step1.purchase.json; step 2: test_data/TD-TC-010449.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010450 |  | PASS | step 1: test_data/TD-TC-010450.step1.purchase.json; step 2: test_data/TD-TC-010450.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010451 |  | PASS | step 1: test_data/TD-TC-010451.step1.purchase.json; step 2: test_data/TD-TC-010451.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010452 |  | PASS | step 1: test_data/TD-TC-010452.step1.purchase.json; step 2: test_data/TD-TC-010452.step2.timeout-reversal.json; step 3: test_data/TD-TC-010452.step3.timeout-reversal.json; step 4: test_data/TD-TC-010452.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010453 |  | PASS | step 1: test_data/TD-TC-010453.step1.purchase.json; step 2: test_data/TD-TC-010453.step2.reversal.json; step 3: test_data/TD-TC-010453.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010454 |  | PASS | step 1: test_data/TD-TC-010454.step1.purchase.json; step 2: test_data/TD-TC-010454.step2.timeout-reversal.json; step 3: test_data/TD-TC-010454.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010455 |  | PASS | step 1: test_data/TD-TC-010455.step1.purchase.json; step 2: test_data/TD-TC-010455.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010458 |  | PASS | test_data/TD-TC-010458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010459 |  | PASS | test_data/TD-TC-010459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL | business_scenario | request | TC-010461 |  | PASS | test_data/TD-TC-010461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010653 |  | PASS | test_data/TD-TC-010653.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010654 |  | PASS | test_data/TD-TC-010654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010655 |  | PASS | step 1: test_data/TD-TC-010655.step1.return.json; step 2: test_data/TD-TC-010655.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010656 |  | PASS | step 1: test_data/TD-TC-010656.step1.return.json; step 2: test_data/TD-TC-010656.step2.void-return.json; step 3: test_data/TD-TC-010656.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010657 |  | PASS | step 1: test_data/TD-TC-010657.step1.return.json; step 2: test_data/TD-TC-010657.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010658 |  | PASS | test_data/TD-TC-010658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010671 |  | PASS | test_data/TD-TC-010671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010672 |  | PASS | test_data/TD-TC-010672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010673 |  | PASS | step 1: test_data/TD-TC-010673.step1.return.json; step 2: test_data/TD-TC-010673.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010674 |  | PASS | step 1: test_data/TD-TC-010674.step1.return.json; step 2: test_data/TD-TC-010674.step2.void-return.json; step 3: test_data/TD-TC-010674.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010675 |  | PASS | step 1: test_data/TD-TC-010675.step1.return.json; step 2: test_data/TD-TC-010675.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010676 |  | PASS | test_data/TD-TC-010676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010633 |  | PASS | test_data/TD-TC-010633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010634 |  | PASS | test_data/TD-TC-010634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010635 |  | PASS | step 1: test_data/TD-TC-010635.step1.return.json; step 2: test_data/TD-TC-010635.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010636 |  | PASS | step 1: test_data/TD-TC-010636.step1.return.json; step 2: test_data/TD-TC-010636.step2.void-return.json; step 3: test_data/TD-TC-010636.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010637 |  | PASS | step 1: test_data/TD-TC-010637.step1.return.json; step 2: test_data/TD-TC-010637.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010638 |  | PASS | test_data/TD-TC-010638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010700 |  | PASS | test_data/TD-TC-010700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010701 |  | PASS | test_data/TD-TC-010701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT | business_scenario | request | TC-010704 |  | PASS | test_data/TD-TC-010704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-010640 |  | PASS | test_data/TD-TC-010640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-010641 |  | PASS | test_data/TD-TC-010641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-010642 |  | PASS | step 1: test_data/TD-TC-010642.step1.return.json; step 2: test_data/TD-TC-010642.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-010643 |  | PASS | step 1: test_data/TD-TC-010643.step1.return.json; step 2: test_data/TD-TC-010643.step2.void-return.json; step 3: test_data/TD-TC-010643.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-010644 |  | PASS | step 1: test_data/TD-TC-010644.step1.return.json; step 2: test_data/TD-TC-010644.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-010645 |  | PASS | test_data/TD-TC-010645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK | business_scenario | request | TC-010665 |  | PASS | test_data/TD-TC-010665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK | business_scenario | request | TC-010666 |  | PASS | test_data/TD-TC-010666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK | business_scenario | request | TC-010667 |  | PASS | step 1: test_data/TD-TC-010667.step1.return.json; step 2: test_data/TD-TC-010667.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK | business_scenario | request | TC-010668 |  | PASS | step 1: test_data/TD-TC-010668.step1.return.json; step 2: test_data/TD-TC-010668.step2.void-return.json; step 3: test_data/TD-TC-010668.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK | business_scenario | request | TC-010669 |  | PASS | step 1: test_data/TD-TC-010669.step1.return.json; step 2: test_data/TD-TC-010669.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK | business_scenario | request | TC-010670 |  | PASS | test_data/TD-TC-010670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE | business_scenario | request | TC-010647 |  | PASS | test_data/TD-TC-010647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE | business_scenario | request | TC-010648 |  | PASS | test_data/TD-TC-010648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE | business_scenario | request | TC-010649 |  | PASS | step 1: test_data/TD-TC-010649.step1.return.json; step 2: test_data/TD-TC-010649.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE | business_scenario | request | TC-010650 |  | PASS | step 1: test_data/TD-TC-010650.step1.return.json; step 2: test_data/TD-TC-010650.step2.void-return.json; step 3: test_data/TD-TC-010650.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE | business_scenario | request | TC-010651 |  | PASS | step 1: test_data/TD-TC-010651.step1.return.json; step 2: test_data/TD-TC-010651.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL | business_scenario | request | TC-010659 |  | PASS | test_data/TD-TC-010659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL | business_scenario | request | TC-010660 |  | PASS | test_data/TD-TC-010660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL | business_scenario | request | TC-010661 |  | PASS | step 1: test_data/TD-TC-010661.step1.return.json; step 2: test_data/TD-TC-010661.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL | business_scenario | request | TC-010662 |  | PASS | step 1: test_data/TD-TC-010662.step1.return.json; step 2: test_data/TD-TC-010662.step2.void-return.json; step 3: test_data/TD-TC-010662.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL | business_scenario | request | TC-010663 |  | PASS | step 1: test_data/TD-TC-010663.step1.return.json; step 2: test_data/TD-TC-010663.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL | business_scenario | request | TC-010664 |  | PASS | test_data/TD-TC-010664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-26263E11 | BUYPASS ATL105 Citi Proprietary | TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-26263E11 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Citi Proprietary
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010683** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe — TC-010683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010683.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010684** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe — TC-010684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010684.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010685** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe — TC-010685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010685.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-010685.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010685.step2.totals.json`
  - **TC-010686** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe — TC-010686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010686.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010695** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device — TC-010695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010695.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010696** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device — TC-010696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010696.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010697** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device — TC-010697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010697.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-010697.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010697.step2.totals.json`
  - **TC-010698** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device — TC-010698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010698.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010691** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback — TC-010691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010691.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010692** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback — TC-010692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010692.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010693** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback — TC-010693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010693.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-010693.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010693.step2.totals.json`
  - **TC-010694** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback — TC-010694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010694.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010677** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe — TC-010677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010677.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010678** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe — TC-010678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010678.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010679** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe — TC-010679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010679.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-010679.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010679.step2.totals.json`
  - **TC-010680** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe — TC-010680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010680.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010681** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe — TC-010681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010681.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010682** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe — TC-010682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010682.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010687** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed — TC-010687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010687.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010688** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed — TC-010688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010688.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-010689** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed — TC-010689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010689.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-010689.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010689.step2.totals.json`
  - **TC-010690** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed — TC-010690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010690.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010575** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010575.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010576** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010576.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010577** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010577.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010577.step2.completion.json`
  - **TC-010578** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010578.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010578.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010578.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010578.step3.reversal.json`
  - **TC-010579** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010579.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010579.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010579.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010579.step3.timeout-reversal.json`
  - **TC-010580** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010580.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010580.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010580.step2.completion.json`
  - **TC-010581** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010581.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010581.step2.completion.json`
  - **TC-010582** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010582.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010582.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010582.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010582.step3.totals.json`
  - **TC-010583** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010583.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010583.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010583.step2.totals.json`
  - **TC-010584** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010584.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010584.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010584.step2.completion.json`
  - **TC-010585** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe — TC-010585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010585.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010608** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010608.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010609** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010610** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010610.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010610.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010610.step2.completion.json`
  - **TC-010611** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010611.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010611.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010611.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010611.step3.reversal.json`
  - **TC-010612** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010612.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010612.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010612.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010612.step3.timeout-reversal.json`
  - **TC-010613** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010613.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010613.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010613.step2.completion.json`
  - **TC-010614** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010614.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010614.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010614.step2.completion.json`
  - **TC-010615** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010615.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010615.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010615.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010615.step3.totals.json`
  - **TC-010616** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010616.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010616.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010616.step2.totals.json`
  - **TC-010617** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010617.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010617.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010617.step2.completion.json`
  - **TC-010618** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-010618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010618.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010536** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010536.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010537** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010537.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010538** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010538.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010538.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010538.step2.completion.json`
  - **TC-010539** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010539.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010539.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010539.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010539.step3.reversal.json`
  - **TC-010540** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010540.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010540.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010540.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010540.step3.timeout-reversal.json`
  - **TC-010541** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010541.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010541.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010541.step2.completion.json`
  - **TC-010542** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010542.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010542.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010542.step2.completion.json`
  - **TC-010543** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010543.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010543.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010543.step2.completion.json`
  - **TC-010544** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010544.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010544.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010544.step2.completion.json`
  - **TC-010545** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010545.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010545.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010545.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010545.step3.totals.json`
  - **TC-010546** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010546.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010546.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010546.step2.totals.json`
  - **TC-010547** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010547.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010548** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip — TC-010548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010548.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010548.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010548.step2.completion.json`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010550** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010550.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010551** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010551.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010552** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010552.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010552.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010552.step2.completion.json`
  - **TC-010553** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010553.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010553.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010553.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010553.step3.reversal.json`
  - **TC-010554** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010554.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010554.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010554.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010554.step3.timeout-reversal.json`
  - **TC-010555** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010555.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010555.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010555.step2.completion.json`
  - **TC-010556** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010556.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010556.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010556.step2.completion.json`
  - **TC-010557** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010557.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010557.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010557.step2.completion.json`
  - **TC-010558** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010558.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010558.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010558.step2.completion.json`
  - **TC-010559** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010559.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010559.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010559.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010559.step3.totals.json`
  - **TC-010560** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010560.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010560.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010560.step2.totals.json`
  - **TC-010561** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010561.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010562** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip — TC-010562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010562.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010562.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010562.step2.completion.json`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010597** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010597.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010598** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010598.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010599** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010599.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010599.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010599.step2.completion.json`
  - **TC-010600** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010600.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010600.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010600.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010600.step3.reversal.json`
  - **TC-010601** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010601.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010601.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010601.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010601.step3.timeout-reversal.json`
  - **TC-010602** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010602.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010602.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010602.step2.completion.json`
  - **TC-010603** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010603.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010603.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010603.step2.completion.json`
  - **TC-010604** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010604.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010604.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010604.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010604.step3.totals.json`
  - **TC-010605** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010605.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010605.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010605.step2.totals.json`
  - **TC-010606** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010606.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010606.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010606.step2.completion.json`
  - **TC-010607** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback — TC-010607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010607.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010564** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010564.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010565** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010565.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010566** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010566.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010566.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010566.step2.completion.json`
  - **TC-010567** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010567.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010567.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010567.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010567.step3.reversal.json`
  - **TC-010568** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010568.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010568.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010568.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010568.step3.timeout-reversal.json`
  - **TC-010569** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010569.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010569.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010569.step2.completion.json`
  - **TC-010570** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010570.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010570.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010570.step2.completion.json`
  - **TC-010571** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010571.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010571.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010571.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010571.step3.totals.json`
  - **TC-010572** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010572.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010572.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010572.step2.totals.json`
  - **TC-010573** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe — TC-010573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010573.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010573.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010573.step2.completion.json`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010586** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010586.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010587** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010587.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010588** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010588.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010588.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010588.step2.completion.json`
  - **TC-010589** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010589.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010589.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010589.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010589.step3.reversal.json`
  - **TC-010590** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010590.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010590.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010590.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010590.step3.timeout-reversal.json`
  - **TC-010591** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010591.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010591.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010591.step2.completion.json`
  - **TC-010592** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010592.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010592.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010592.step2.completion.json`
  - **TC-010593** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010593.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010593.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010593.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010593.step3.totals.json`
  - **TC-010594** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010594.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010594.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010594.step2.totals.json`
  - **TC-010595** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010595.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010595.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010595.step2.completion.json`
  - **TC-010596** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed — TC-010596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010596.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010619** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010619.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010620** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010620.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010621** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010621.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-010621.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-010621.step2.completion.json`
  - **TC-010622** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010622.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-010622.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-010622.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010622.step3.totals.json`
  - **TC-010623** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010623.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-010623.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010623.step2.totals.json`
  - **TC-010624** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010624.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-010624.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-010624.step2.completion.json`
  - **TC-010625** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010625.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010626** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010626.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010627** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010627.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010628** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010628.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010629** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010629.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010630** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010630.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010631** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010631.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010632** — BUYPASS ATL105 Citi Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-010632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010632.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010525** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010525.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010526** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010526.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010527** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010527.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010527.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-010527.step2.moto-reversal.json`
  - **TC-010528** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010528.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010528.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010528.step2.timeout-reversal.json`
  - **TC-010529** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010529.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010529.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010529.step2.timeout-reversal.json`
  - **TC-010530** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010530.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010530.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010530.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010530.step3.moto-purchase.json`
  - **TC-010531** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010531.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010531.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-010531.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010531.step3.totals.json`
  - **TC-010532** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010532.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010532.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010532.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010532.step3.totals.json`
  - **TC-010533** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010533.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-010533.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010533.step2.totals.json`
  - **TC-010534** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010534.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010535** — BUYPASS ATL105 Citi Proprietary Mail/Phone Purchase – Manual / Keyed — TC-010535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010535.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010399** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010399.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010400** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010400.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010402** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010402.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010403** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010403.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010404** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010404.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010406** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010406.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010407** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010407.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010411** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010411.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010412** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010412.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010413** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010413.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010414** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010414.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010414.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010414.step2.reversal.json`
  - **TC-010415** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010415.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010415.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010415.step2.timeout-reversal.json`
  - **TC-010416** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010416.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010416.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010416.step2.void.json`
  - **TC-010417** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010417.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010417.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010417.step2.timeout-reversal.json`
  - **TC-010418** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010418.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010418.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010418.step2.split-tender.json`
  - **TC-010419** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010419.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010419.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010419.step2.timeout-reversal.json`
  - **TC-010420** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010420.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010420.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010420.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010420.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010420.step4.timeout-reversal.json`
  - **TC-010421** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010421.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010421.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010421.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010421.step3.totals.json`
  - **TC-010422** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010422.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010422.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010422.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010422.step3.totals.json`
  - **TC-010423** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010423.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010423.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010423.step2.totals.json`
  - **TC-010426** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010426.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010427** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010427.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010429** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-010429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010429.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010493** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010493.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010494** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010494.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010496** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010496.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010497** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010497.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010498** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010498.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010500** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010500.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010501** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010501.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010505** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010505.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010506** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010507** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010507.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010508** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010508.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010509** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010509.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010509.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010509.step2.reversal.json`
  - **TC-010510** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010510.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010510.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010510.step2.timeout-reversal.json`
  - **TC-010511** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010511.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010511.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010511.step2.void.json`
  - **TC-010512** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010512.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010512.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010512.step2.timeout-reversal.json`
  - **TC-010513** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010513.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010513.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010513.step2.split-tender.json`
  - **TC-010514** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010514.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010514.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010514.step2.timeout-reversal.json`
  - **TC-010515** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010515.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010515.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010515.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010515.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010515.step4.timeout-reversal.json`
  - **TC-010516** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010516.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010516.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010516.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010516.step3.totals.json`
  - **TC-010517** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010517.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010517.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010517.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010517.step3.totals.json`
  - **TC-010518** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010518.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010518.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010518.step2.totals.json`
  - **TC-010521** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010521.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010522** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010522.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010524** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-010524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010524.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010298** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010298.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010299** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010299.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010301** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010301.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010302** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010302.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010303** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010303.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010305** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010305.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010306** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010306.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010310** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010310.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010311** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010311.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010312** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010312.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010313** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010313.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010315** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010315.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010315.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010315.step2.reversal.json`
  - **TC-010316** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010316.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010316.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010316.step2.timeout-reversal.json`
  - **TC-010317** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010317.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010317.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010317.step2.void.json`
  - **TC-010318** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010318.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010318.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010318.step2.timeout-reversal.json`
  - **TC-010319** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010319.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010319.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010319.step2.split-tender.json`
  - **TC-010320** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010320.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010320.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010320.step2.timeout-reversal.json`
  - **TC-010321** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010321.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010321.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010321.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010321.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010321.step4.timeout-reversal.json`
  - **TC-010322** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010322.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010322.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010322.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010322.step3.totals.json`
  - **TC-010323** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010323.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010323.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010323.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010323.step3.totals.json`
  - **TC-010324** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010324.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010324.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010324.step2.totals.json`
  - **TC-010328** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010328.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010330** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010330.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010703** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010703.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010705** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip — TC-010705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010705.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010331** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010331.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010332** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010332.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010334** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010334.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010335** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010335.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010336** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010336.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010338** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010338.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010339** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010339.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010343** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010343.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010344** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010344.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010345** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010345.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010347** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010347.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010347.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010347.step2.reversal.json`
  - **TC-010348** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010348.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010348.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010348.step2.timeout-reversal.json`
  - **TC-010349** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010349.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010349.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010349.step2.void.json`
  - **TC-010350** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010350.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010350.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010350.step2.timeout-reversal.json`
  - **TC-010351** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010351.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010351.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010351.step2.split-tender.json`
  - **TC-010352** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010352.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010352.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010352.step2.timeout-reversal.json`
  - **TC-010353** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010353.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010353.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010353.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010353.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010353.step4.timeout-reversal.json`
  - **TC-010354** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010354.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010354.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010354.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010354.step3.totals.json`
  - **TC-010355** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010355.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010355.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010355.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010355.step3.totals.json`
  - **TC-010356** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010356.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010356.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010356.step2.totals.json`
  - **TC-010360** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010360.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010362** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010362.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010702** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip — TC-010702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010702.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010462** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010462.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010463** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010463.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010465** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010465.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010466** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010466.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010467** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010467.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010469** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010469.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010470** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010470.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010474** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010474.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010475** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010475.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010476** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010476.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010477** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010477.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010477.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010477.step2.reversal.json`
  - **TC-010478** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010478.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010478.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010478.step2.timeout-reversal.json`
  - **TC-010479** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010479.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010479.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010479.step2.void.json`
  - **TC-010480** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010480.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010480.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010480.step2.timeout-reversal.json`
  - **TC-010481** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010481.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010481.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010481.step2.split-tender.json`
  - **TC-010482** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010482.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010482.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010482.step2.timeout-reversal.json`
  - **TC-010483** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010483.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010483.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010483.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010483.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010483.step4.timeout-reversal.json`
  - **TC-010484** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010484.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010484.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010484.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010484.step3.totals.json`
  - **TC-010485** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010485.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010485.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010485.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010485.step3.totals.json`
  - **TC-010486** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010486.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010486.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010486.step2.totals.json`
  - **TC-010489** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010489.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010490** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010490.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010492** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback — TC-010492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010492.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010363** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010363.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010364** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010364.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010366** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010366.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010367** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010367.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010368** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010368.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010370** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010370.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010371** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010371.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010375** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010375.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010376** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010376.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010377** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010378** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010378.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010379** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010379.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010380** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010380.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010381** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010381.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010381.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010381.step2.reversal.json`
  - **TC-010382** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010382.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010382.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010382.step2.timeout-reversal.json`
  - **TC-010383** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010383.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010383.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010383.step2.void.json`
  - **TC-010384** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010384.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010384.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010384.step2.timeout-reversal.json`
  - **TC-010385** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010385.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010385.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010385.step2.split-tender.json`
  - **TC-010386** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010386.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010386.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010386.step2.timeout-reversal.json`
  - **TC-010387** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010387.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010387.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010387.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010387.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010387.step4.timeout-reversal.json`
  - **TC-010388** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010388.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010388.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010388.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010388.step3.totals.json`
  - **TC-010389** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010389.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010389.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010389.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010389.step3.totals.json`
  - **TC-010390** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010390.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010390.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010390.step2.totals.json`
  - **TC-010394** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010394.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010396** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010396.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010397** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010397.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010398** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe — TC-010398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010398.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010430** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010430.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010431** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010431.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010433** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010433.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010434** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010434.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010435** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010435.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010437** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010437.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010438** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010438.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010442** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010442.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010443** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010443.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010444** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010444.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010445** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010445.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010446** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010446.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010446.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010446.step2.reversal.json`
  - **TC-010447** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010447.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010447.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010447.step2.timeout-reversal.json`
  - **TC-010448** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010448.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010448.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010448.step2.void.json`
  - **TC-010449** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010449.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010449.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010449.step2.timeout-reversal.json`
  - **TC-010450** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010450.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010450.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010450.step2.split-tender.json`
  - **TC-010451** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010451.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010451.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010451.step2.timeout-reversal.json`
  - **TC-010452** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010452.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010452.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010452.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010452.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010452.step4.timeout-reversal.json`
  - **TC-010453** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010453.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010453.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010453.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010453.step3.totals.json`
  - **TC-010454** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010454.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010454.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010454.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010454.step3.totals.json`
  - **TC-010455** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010455.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010455.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010455.step2.totals.json`
  - **TC-010458** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010458.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010459** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010459.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010461** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed — TC-010461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010461.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010653** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-010653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010653.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010654** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-010654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010654.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010655** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-010655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010655.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010655.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010655.step2.void-return.json`
  - **TC-010656** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-010656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010656.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010656.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010656.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010656.step3.totals.json`
  - **TC-010657** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-010657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010657.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010657.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010657.step2.totals.json`
  - **TC-010658** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-010658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010658.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010671** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-010671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010671.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010672** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-010672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010672.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010673** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-010673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010673.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010673.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010673.step2.void-return.json`
  - **TC-010674** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-010674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010674.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010674.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010674.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010674.step3.totals.json`
  - **TC-010675** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-010675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010675.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010675.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010675.step2.totals.json`
  - **TC-010676** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-010676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010676.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010633** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010633.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010634** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010634.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010635** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010635.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010635.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010635.step2.void-return.json`
  - **TC-010636** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010636.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010636.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010636.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010636.step3.totals.json`
  - **TC-010637** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010637.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010637.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010637.step2.totals.json`
  - **TC-010638** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010638.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010700** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010700.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-010701** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010701.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-010704** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip — TC-010704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010704.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010640** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip — TC-010640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010640.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010641** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip — TC-010641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010641.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010642** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip — TC-010642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010642.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010642.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010642.step2.void-return.json`
  - **TC-010643** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip — TC-010643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010643.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010643.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010643.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010643.step3.totals.json`
  - **TC-010644** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip — TC-010644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010644.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010644.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010644.step2.totals.json`
  - **TC-010645** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip — TC-010645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010645.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010665** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback — TC-010665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010665.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010666** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback — TC-010666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010666.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010667** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback — TC-010667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010667.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010667.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010667.step2.void-return.json`
  - **TC-010668** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback — TC-010668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010668.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010668.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010668.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010668.step3.totals.json`
  - **TC-010669** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback — TC-010669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010669.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010669.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010669.step2.totals.json`
  - **TC-010670** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback — TC-010670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010670.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010647** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe — TC-010647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010647.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010648** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe — TC-010648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010648.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010649** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe — TC-010649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010649.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010649.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010649.step2.void-return.json`
  - **TC-010650** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe — TC-010650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010650.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010650.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010650.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010650.step3.totals.json`
  - **TC-010651** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe — TC-010651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010651.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010651.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010651.step2.totals.json`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010659** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed — TC-010659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010659.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010660** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed — TC-010660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010660.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010661** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed — TC-010661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010661.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010661.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010661.step2.void-return.json`
  - **TC-010662** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed — TC-010662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010662.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010662.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010662.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010662.step3.totals.json`
  - **TC-010663** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed — TC-010663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010663.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010663.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010663.step2.totals.json`
  - **TC-010664** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed — TC-010664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010664.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CITI-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Citi Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
