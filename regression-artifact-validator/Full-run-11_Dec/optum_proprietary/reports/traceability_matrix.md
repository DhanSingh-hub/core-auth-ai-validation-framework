# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-e4f621c794` · Filter `full-atl105` · Selection `{"network": ["OPTUM"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:47:52.647094+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:47:54.098615+00:00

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
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026707 |  | PASS | test_data/TD-TC-026707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026708 |  | PASS | test_data/TD-TC-026708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026709 |  | PASS | step 1: test_data/TD-TC-026709.step1.account-verification.json; step 2: test_data/TD-TC-026709.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026710 |  | PASS | test_data/TD-TC-026710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-026719 |  | PASS | test_data/TD-TC-026719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-026720 |  | PASS | test_data/TD-TC-026720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-026721 |  | PASS | step 1: test_data/TD-TC-026721.step1.account-verification.json; step 2: test_data/TD-TC-026721.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-026722 |  | PASS | test_data/TD-TC-026722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-026715 |  | PASS | test_data/TD-TC-026715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-026716 |  | PASS | test_data/TD-TC-026716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-026717 |  | PASS | step 1: test_data/TD-TC-026717.step1.account-verification.json; step 2: test_data/TD-TC-026717.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-026718 |  | PASS | test_data/TD-TC-026718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-026701 |  | PASS | test_data/TD-TC-026701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-026702 |  | PASS | test_data/TD-TC-026702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-026703 |  | PASS | step 1: test_data/TD-TC-026703.step1.account-verification.json; step 2: test_data/TD-TC-026703.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-026704 |  | PASS | test_data/TD-TC-026704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-026705 |  | PASS | test_data/TD-TC-026705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-026706 |  | PASS | test_data/TD-TC-026706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-026711 |  | PASS | test_data/TD-TC-026711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-026712 |  | PASS | test_data/TD-TC-026712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-026713 |  | PASS | step 1: test_data/TD-TC-026713.step1.account-verification.json; step 2: test_data/TD-TC-026713.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-026714 |  | PASS | test_data/TD-TC-026714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026599 |  | PASS | test_data/TD-TC-026599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026600 |  | PASS | test_data/TD-TC-026600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026601 |  | PASS | step 1: test_data/TD-TC-026601.step1.auth-only.json; step 2: test_data/TD-TC-026601.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026602 |  | PASS | step 1: test_data/TD-TC-026602.step1.auth-only.json; step 2: test_data/TD-TC-026602.step2.completion.json; step 3: test_data/TD-TC-026602.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026603 |  | PASS | step 1: test_data/TD-TC-026603.step1.auth-only.json; step 2: test_data/TD-TC-026603.step2.completion.json; step 3: test_data/TD-TC-026603.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026604 |  | PASS | step 1: test_data/TD-TC-026604.step1.auth-only.json; step 2: test_data/TD-TC-026604.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026605 |  | PASS | step 1: test_data/TD-TC-026605.step1.auth-only.json; step 2: test_data/TD-TC-026605.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026606 |  | PASS | step 1: test_data/TD-TC-026606.step1.auth-only.json; step 2: test_data/TD-TC-026606.step2.completion.json; step 3: test_data/TD-TC-026606.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026607 |  | PASS | step 1: test_data/TD-TC-026607.step1.auth-only.json; step 2: test_data/TD-TC-026607.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026608 |  | PASS | step 1: test_data/TD-TC-026608.step1.auth-only.json; step 2: test_data/TD-TC-026608.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026609 |  | PASS | test_data/TD-TC-026609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026632 |  | PASS | test_data/TD-TC-026632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026633 |  | PASS | test_data/TD-TC-026633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026634 |  | PASS | step 1: test_data/TD-TC-026634.step1.auth-only.json; step 2: test_data/TD-TC-026634.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026635 |  | PASS | step 1: test_data/TD-TC-026635.step1.auth-only.json; step 2: test_data/TD-TC-026635.step2.completion.json; step 3: test_data/TD-TC-026635.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026636 |  | PASS | step 1: test_data/TD-TC-026636.step1.auth-only.json; step 2: test_data/TD-TC-026636.step2.completion.json; step 3: test_data/TD-TC-026636.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026637 |  | PASS | step 1: test_data/TD-TC-026637.step1.auth-only.json; step 2: test_data/TD-TC-026637.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026638 |  | PASS | step 1: test_data/TD-TC-026638.step1.auth-only.json; step 2: test_data/TD-TC-026638.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026639 |  | PASS | step 1: test_data/TD-TC-026639.step1.auth-only.json; step 2: test_data/TD-TC-026639.step2.completion.json; step 3: test_data/TD-TC-026639.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026640 |  | PASS | step 1: test_data/TD-TC-026640.step1.auth-only.json; step 2: test_data/TD-TC-026640.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026641 |  | PASS | step 1: test_data/TD-TC-026641.step1.auth-only.json; step 2: test_data/TD-TC-026641.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026642 |  | PASS | test_data/TD-TC-026642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026560 |  | PASS | test_data/TD-TC-026560.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026561 |  | PASS | test_data/TD-TC-026561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026562 |  | PASS | step 1: test_data/TD-TC-026562.step1.auth-only.json; step 2: test_data/TD-TC-026562.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026563 |  | PASS | step 1: test_data/TD-TC-026563.step1.auth-only.json; step 2: test_data/TD-TC-026563.step2.completion.json; step 3: test_data/TD-TC-026563.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026564 |  | PASS | step 1: test_data/TD-TC-026564.step1.auth-only.json; step 2: test_data/TD-TC-026564.step2.completion.json; step 3: test_data/TD-TC-026564.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026565 |  | PASS | step 1: test_data/TD-TC-026565.step1.auth-only.json; step 2: test_data/TD-TC-026565.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026566 |  | PASS | step 1: test_data/TD-TC-026566.step1.auth-only.json; step 2: test_data/TD-TC-026566.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026567 |  | PASS | step 1: test_data/TD-TC-026567.step1.auth-only.json; step 2: test_data/TD-TC-026567.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026568 |  | PASS | step 1: test_data/TD-TC-026568.step1.auth-only.json; step 2: test_data/TD-TC-026568.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026569 |  | PASS | step 1: test_data/TD-TC-026569.step1.auth-only.json; step 2: test_data/TD-TC-026569.step2.completion.json; step 3: test_data/TD-TC-026569.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026570 |  | PASS | step 1: test_data/TD-TC-026570.step1.auth-only.json; step 2: test_data/TD-TC-026570.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026571 |  | PASS | test_data/TD-TC-026571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-026572 |  | PASS | step 1: test_data/TD-TC-026572.step1.auth-only.json; step 2: test_data/TD-TC-026572.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026574 |  | PASS | test_data/TD-TC-026574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026575 |  | PASS | test_data/TD-TC-026575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026576 |  | PASS | step 1: test_data/TD-TC-026576.step1.auth-only.json; step 2: test_data/TD-TC-026576.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026577 |  | PASS | step 1: test_data/TD-TC-026577.step1.auth-only.json; step 2: test_data/TD-TC-026577.step2.completion.json; step 3: test_data/TD-TC-026577.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026578 |  | PASS | step 1: test_data/TD-TC-026578.step1.auth-only.json; step 2: test_data/TD-TC-026578.step2.completion.json; step 3: test_data/TD-TC-026578.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026579 |  | PASS | step 1: test_data/TD-TC-026579.step1.auth-only.json; step 2: test_data/TD-TC-026579.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026580 |  | PASS | step 1: test_data/TD-TC-026580.step1.auth-only.json; step 2: test_data/TD-TC-026580.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026581 |  | PASS | step 1: test_data/TD-TC-026581.step1.auth-only.json; step 2: test_data/TD-TC-026581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026582 |  | PASS | step 1: test_data/TD-TC-026582.step1.auth-only.json; step 2: test_data/TD-TC-026582.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026583 |  | PASS | step 1: test_data/TD-TC-026583.step1.auth-only.json; step 2: test_data/TD-TC-026583.step2.completion.json; step 3: test_data/TD-TC-026583.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026584 |  | PASS | step 1: test_data/TD-TC-026584.step1.auth-only.json; step 2: test_data/TD-TC-026584.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026585 |  | PASS | test_data/TD-TC-026585.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-026586 |  | PASS | step 1: test_data/TD-TC-026586.step1.auth-only.json; step 2: test_data/TD-TC-026586.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026621 |  | PASS | test_data/TD-TC-026621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026622 |  | PASS | test_data/TD-TC-026622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026623 |  | PASS | step 1: test_data/TD-TC-026623.step1.auth-only.json; step 2: test_data/TD-TC-026623.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026624 |  | PASS | step 1: test_data/TD-TC-026624.step1.auth-only.json; step 2: test_data/TD-TC-026624.step2.completion.json; step 3: test_data/TD-TC-026624.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026625 |  | PASS | step 1: test_data/TD-TC-026625.step1.auth-only.json; step 2: test_data/TD-TC-026625.step2.completion.json; step 3: test_data/TD-TC-026625.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026626 |  | PASS | step 1: test_data/TD-TC-026626.step1.auth-only.json; step 2: test_data/TD-TC-026626.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026627 |  | PASS | step 1: test_data/TD-TC-026627.step1.auth-only.json; step 2: test_data/TD-TC-026627.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026628 |  | PASS | step 1: test_data/TD-TC-026628.step1.auth-only.json; step 2: test_data/TD-TC-026628.step2.completion.json; step 3: test_data/TD-TC-026628.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026629 |  | PASS | step 1: test_data/TD-TC-026629.step1.auth-only.json; step 2: test_data/TD-TC-026629.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026630 |  | PASS | step 1: test_data/TD-TC-026630.step1.auth-only.json; step 2: test_data/TD-TC-026630.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-026631 |  | PASS | test_data/TD-TC-026631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026588 |  | PASS | test_data/TD-TC-026588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026589 |  | PASS | test_data/TD-TC-026589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026590 |  | PASS | step 1: test_data/TD-TC-026590.step1.auth-only.json; step 2: test_data/TD-TC-026590.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026591 |  | PASS | step 1: test_data/TD-TC-026591.step1.auth-only.json; step 2: test_data/TD-TC-026591.step2.completion.json; step 3: test_data/TD-TC-026591.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026592 |  | PASS | step 1: test_data/TD-TC-026592.step1.auth-only.json; step 2: test_data/TD-TC-026592.step2.completion.json; step 3: test_data/TD-TC-026592.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026593 |  | PASS | step 1: test_data/TD-TC-026593.step1.auth-only.json; step 2: test_data/TD-TC-026593.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026594 |  | PASS | step 1: test_data/TD-TC-026594.step1.auth-only.json; step 2: test_data/TD-TC-026594.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026595 |  | PASS | step 1: test_data/TD-TC-026595.step1.auth-only.json; step 2: test_data/TD-TC-026595.step2.completion.json; step 3: test_data/TD-TC-026595.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026596 |  | PASS | step 1: test_data/TD-TC-026596.step1.auth-only.json; step 2: test_data/TD-TC-026596.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026597 |  | PASS | step 1: test_data/TD-TC-026597.step1.auth-only.json; step 2: test_data/TD-TC-026597.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026610 |  | PASS | test_data/TD-TC-026610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026611 |  | PASS | test_data/TD-TC-026611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026612 |  | PASS | step 1: test_data/TD-TC-026612.step1.auth-only.json; step 2: test_data/TD-TC-026612.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026613 |  | PASS | step 1: test_data/TD-TC-026613.step1.auth-only.json; step 2: test_data/TD-TC-026613.step2.completion.json; step 3: test_data/TD-TC-026613.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026614 |  | PASS | step 1: test_data/TD-TC-026614.step1.auth-only.json; step 2: test_data/TD-TC-026614.step2.completion.json; step 3: test_data/TD-TC-026614.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026615 |  | PASS | step 1: test_data/TD-TC-026615.step1.auth-only.json; step 2: test_data/TD-TC-026615.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026616 |  | PASS | step 1: test_data/TD-TC-026616.step1.auth-only.json; step 2: test_data/TD-TC-026616.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026617 |  | PASS | step 1: test_data/TD-TC-026617.step1.auth-only.json; step 2: test_data/TD-TC-026617.step2.completion.json; step 3: test_data/TD-TC-026617.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026618 |  | PASS | step 1: test_data/TD-TC-026618.step1.auth-only.json; step 2: test_data/TD-TC-026618.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026619 |  | PASS | step 1: test_data/TD-TC-026619.step1.auth-only.json; step 2: test_data/TD-TC-026619.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL | business_scenario | request | TC-026620 |  | PASS | test_data/TD-TC-026620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026643 |  | PASS | test_data/TD-TC-026643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026644 |  | PASS | test_data/TD-TC-026644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026645 |  | PASS | step 1: test_data/TD-TC-026645.step1.moto-auth-only.json; step 2: test_data/TD-TC-026645.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026646 |  | PASS | step 1: test_data/TD-TC-026646.step1.moto-auth-only.json; step 2: test_data/TD-TC-026646.step2.completion.json; step 3: test_data/TD-TC-026646.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026647 |  | PASS | step 1: test_data/TD-TC-026647.step1.moto-auth-only.json; step 2: test_data/TD-TC-026647.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026648 |  | PASS | step 1: test_data/TD-TC-026648.step1.moto-auth-only.json; step 2: test_data/TD-TC-026648.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026649 |  | PASS | test_data/TD-TC-026649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026650 |  | PASS | test_data/TD-TC-026650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026651 |  | PASS | test_data/TD-TC-026651.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026652 |  | PASS | test_data/TD-TC-026652.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026653 |  | PASS | test_data/TD-TC-026653.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026654 |  | PASS | test_data/TD-TC-026654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026655 |  | PASS | test_data/TD-TC-026655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-026656 |  | PASS | test_data/TD-TC-026656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026549 |  | PASS | test_data/TD-TC-026549.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026550 |  | PASS | test_data/TD-TC-026550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026551 |  | PASS | step 1: test_data/TD-TC-026551.step1.moto-purchase.json; step 2: test_data/TD-TC-026551.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026552 |  | PASS | step 1: test_data/TD-TC-026552.step1.moto-purchase.json; step 2: test_data/TD-TC-026552.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026553 |  | PASS | step 1: test_data/TD-TC-026553.step1.moto-purchase.json; step 2: test_data/TD-TC-026553.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026554 |  | PASS | step 1: test_data/TD-TC-026554.step1.moto-purchase.json; step 2: test_data/TD-TC-026554.step2.timeout-reversal.json; step 3: test_data/TD-TC-026554.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026555 |  | PASS | step 1: test_data/TD-TC-026555.step1.moto-purchase.json; step 2: test_data/TD-TC-026555.step2.moto-reversal.json; step 3: test_data/TD-TC-026555.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026556 |  | PASS | step 1: test_data/TD-TC-026556.step1.moto-purchase.json; step 2: test_data/TD-TC-026556.step2.timeout-reversal.json; step 3: test_data/TD-TC-026556.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026557 |  | PASS | step 1: test_data/TD-TC-026557.step1.moto-purchase.json; step 2: test_data/TD-TC-026557.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026558 |  | PASS | test_data/TD-TC-026558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-026559 |  | PASS | test_data/TD-TC-026559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026423 |  | PASS | test_data/TD-TC-026423.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026424 |  | PASS | test_data/TD-TC-026424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026426 |  | PASS | test_data/TD-TC-026426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026427 |  | PASS | test_data/TD-TC-026427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026428 |  | PASS | test_data/TD-TC-026428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026430 |  | PASS | test_data/TD-TC-026430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026431 |  | PASS | test_data/TD-TC-026431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026435 |  | PASS | test_data/TD-TC-026435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026436 |  | PASS | test_data/TD-TC-026436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026437 |  | PASS | test_data/TD-TC-026437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026438 |  | PASS | step 1: test_data/TD-TC-026438.step1.purchase.json; step 2: test_data/TD-TC-026438.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026439 |  | PASS | step 1: test_data/TD-TC-026439.step1.purchase.json; step 2: test_data/TD-TC-026439.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026440 |  | PASS | step 1: test_data/TD-TC-026440.step1.purchase.json; step 2: test_data/TD-TC-026440.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026441 |  | PASS | step 1: test_data/TD-TC-026441.step1.purchase.json; step 2: test_data/TD-TC-026441.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026442 |  | PASS | step 1: test_data/TD-TC-026442.step1.purchase.json; step 2: test_data/TD-TC-026442.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026443 |  | PASS | step 1: test_data/TD-TC-026443.step1.purchase.json; step 2: test_data/TD-TC-026443.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026444 |  | PASS | step 1: test_data/TD-TC-026444.step1.purchase.json; step 2: test_data/TD-TC-026444.step2.timeout-reversal.json; step 3: test_data/TD-TC-026444.step3.timeout-reversal.json; step 4: test_data/TD-TC-026444.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026445 |  | PASS | step 1: test_data/TD-TC-026445.step1.purchase.json; step 2: test_data/TD-TC-026445.step2.reversal.json; step 3: test_data/TD-TC-026445.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026446 |  | PASS | step 1: test_data/TD-TC-026446.step1.purchase.json; step 2: test_data/TD-TC-026446.step2.timeout-reversal.json; step 3: test_data/TD-TC-026446.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026447 |  | PASS | step 1: test_data/TD-TC-026447.step1.purchase.json; step 2: test_data/TD-TC-026447.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026450 |  | PASS | test_data/TD-TC-026450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026451 |  | PASS | test_data/TD-TC-026451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026453 |  | PASS | test_data/TD-TC-026453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026517 |  | PASS | test_data/TD-TC-026517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026518 |  | PASS | test_data/TD-TC-026518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026520 |  | PASS | test_data/TD-TC-026520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026521 |  | PASS | test_data/TD-TC-026521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026522 |  | PASS | test_data/TD-TC-026522.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026524 |  | PASS | test_data/TD-TC-026524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026525 |  | PASS | test_data/TD-TC-026525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026529 |  | PASS | test_data/TD-TC-026529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026530 |  | PASS | test_data/TD-TC-026530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026531 |  | PASS | test_data/TD-TC-026531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026532 |  | PASS | test_data/TD-TC-026532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026533 |  | PASS | step 1: test_data/TD-TC-026533.step1.purchase.json; step 2: test_data/TD-TC-026533.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026534 |  | PASS | step 1: test_data/TD-TC-026534.step1.purchase.json; step 2: test_data/TD-TC-026534.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026535 |  | PASS | step 1: test_data/TD-TC-026535.step1.purchase.json; step 2: test_data/TD-TC-026535.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026536 |  | PASS | step 1: test_data/TD-TC-026536.step1.purchase.json; step 2: test_data/TD-TC-026536.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026537 |  | PASS | step 1: test_data/TD-TC-026537.step1.purchase.json; step 2: test_data/TD-TC-026537.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026538 |  | PASS | step 1: test_data/TD-TC-026538.step1.purchase.json; step 2: test_data/TD-TC-026538.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026539 |  | PASS | step 1: test_data/TD-TC-026539.step1.purchase.json; step 2: test_data/TD-TC-026539.step2.timeout-reversal.json; step 3: test_data/TD-TC-026539.step3.timeout-reversal.json; step 4: test_data/TD-TC-026539.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026540 |  | PASS | step 1: test_data/TD-TC-026540.step1.purchase.json; step 2: test_data/TD-TC-026540.step2.reversal.json; step 3: test_data/TD-TC-026540.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026541 |  | PASS | step 1: test_data/TD-TC-026541.step1.purchase.json; step 2: test_data/TD-TC-026541.step2.timeout-reversal.json; step 3: test_data/TD-TC-026541.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026542 |  | PASS | step 1: test_data/TD-TC-026542.step1.purchase.json; step 2: test_data/TD-TC-026542.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026545 |  | PASS | test_data/TD-TC-026545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026546 |  | PASS | test_data/TD-TC-026546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026548 |  | PASS | test_data/TD-TC-026548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026322 |  | PASS | test_data/TD-TC-026322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026323 |  | PASS | test_data/TD-TC-026323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026325 |  | PASS | test_data/TD-TC-026325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026326 |  | PASS | test_data/TD-TC-026326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026327 |  | PASS | test_data/TD-TC-026327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026329 |  | PASS | test_data/TD-TC-026329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026330 |  | PASS | test_data/TD-TC-026330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026334 |  | PASS | test_data/TD-TC-026334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026335 |  | PASS | test_data/TD-TC-026335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026336 |  | PASS | test_data/TD-TC-026336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026337 |  | PASS | test_data/TD-TC-026337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026339 |  | PASS | step 1: test_data/TD-TC-026339.step1.purchase.json; step 2: test_data/TD-TC-026339.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026340 |  | PASS | step 1: test_data/TD-TC-026340.step1.purchase.json; step 2: test_data/TD-TC-026340.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026341 |  | PASS | step 1: test_data/TD-TC-026341.step1.purchase.json; step 2: test_data/TD-TC-026341.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026342 |  | PASS | step 1: test_data/TD-TC-026342.step1.purchase.json; step 2: test_data/TD-TC-026342.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026343 |  | PASS | step 1: test_data/TD-TC-026343.step1.purchase.json; step 2: test_data/TD-TC-026343.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026344 |  | PASS | step 1: test_data/TD-TC-026344.step1.purchase.json; step 2: test_data/TD-TC-026344.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026345 |  | PASS | step 1: test_data/TD-TC-026345.step1.purchase.json; step 2: test_data/TD-TC-026345.step2.timeout-reversal.json; step 3: test_data/TD-TC-026345.step3.timeout-reversal.json; step 4: test_data/TD-TC-026345.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026346 |  | PASS | step 1: test_data/TD-TC-026346.step1.purchase.json; step 2: test_data/TD-TC-026346.step2.reversal.json; step 3: test_data/TD-TC-026346.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026347 |  | PASS | step 1: test_data/TD-TC-026347.step1.purchase.json; step 2: test_data/TD-TC-026347.step2.timeout-reversal.json; step 3: test_data/TD-TC-026347.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026348 |  | PASS | step 1: test_data/TD-TC-026348.step1.purchase.json; step 2: test_data/TD-TC-026348.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026352 |  | PASS | test_data/TD-TC-026352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026354 |  | PASS | test_data/TD-TC-026354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT | business_scenario | request | TC-026727 |  | PASS | test_data/TD-TC-026727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-026729 |  | PASS | test_data/TD-TC-026729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026355 |  | PASS | test_data/TD-TC-026355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026356 |  | PASS | test_data/TD-TC-026356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026358 |  | PASS | test_data/TD-TC-026358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026359 |  | PASS | test_data/TD-TC-026359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026360 |  | PASS | test_data/TD-TC-026360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026362 |  | PASS | test_data/TD-TC-026362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026363 |  | PASS | test_data/TD-TC-026363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026367 |  | PASS | test_data/TD-TC-026367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026368 |  | PASS | test_data/TD-TC-026368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026369 |  | PASS | test_data/TD-TC-026369.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026371 |  | PASS | step 1: test_data/TD-TC-026371.step1.purchase.json; step 2: test_data/TD-TC-026371.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026372 |  | PASS | step 1: test_data/TD-TC-026372.step1.purchase.json; step 2: test_data/TD-TC-026372.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026373 |  | PASS | step 1: test_data/TD-TC-026373.step1.purchase.json; step 2: test_data/TD-TC-026373.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026374 |  | PASS | step 1: test_data/TD-TC-026374.step1.purchase.json; step 2: test_data/TD-TC-026374.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026375 |  | PASS | step 1: test_data/TD-TC-026375.step1.purchase.json; step 2: test_data/TD-TC-026375.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026376 |  | PASS | step 1: test_data/TD-TC-026376.step1.purchase.json; step 2: test_data/TD-TC-026376.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026377 |  | PASS | step 1: test_data/TD-TC-026377.step1.purchase.json; step 2: test_data/TD-TC-026377.step2.timeout-reversal.json; step 3: test_data/TD-TC-026377.step3.timeout-reversal.json; step 4: test_data/TD-TC-026377.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026378 |  | PASS | step 1: test_data/TD-TC-026378.step1.purchase.json; step 2: test_data/TD-TC-026378.step2.reversal.json; step 3: test_data/TD-TC-026378.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026379 |  | PASS | step 1: test_data/TD-TC-026379.step1.purchase.json; step 2: test_data/TD-TC-026379.step2.timeout-reversal.json; step 3: test_data/TD-TC-026379.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026380 |  | PASS | step 1: test_data/TD-TC-026380.step1.purchase.json; step 2: test_data/TD-TC-026380.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026384 |  | PASS | test_data/TD-TC-026384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026386 |  | PASS | test_data/TD-TC-026386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-026726 |  | PASS | test_data/TD-TC-026726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026486 |  | PASS | test_data/TD-TC-026486.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026487 |  | PASS | test_data/TD-TC-026487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026489 |  | PASS | test_data/TD-TC-026489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026490 |  | PASS | test_data/TD-TC-026490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026491 |  | PASS | test_data/TD-TC-026491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026493 |  | PASS | test_data/TD-TC-026493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026494 |  | PASS | test_data/TD-TC-026494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026498 |  | PASS | test_data/TD-TC-026498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026499 |  | PASS | test_data/TD-TC-026499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026500 |  | PASS | test_data/TD-TC-026500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026501 |  | PASS | step 1: test_data/TD-TC-026501.step1.purchase.json; step 2: test_data/TD-TC-026501.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026502 |  | PASS | step 1: test_data/TD-TC-026502.step1.purchase.json; step 2: test_data/TD-TC-026502.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026503 |  | PASS | step 1: test_data/TD-TC-026503.step1.purchase.json; step 2: test_data/TD-TC-026503.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026504 |  | PASS | step 1: test_data/TD-TC-026504.step1.purchase.json; step 2: test_data/TD-TC-026504.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026505 |  | PASS | step 1: test_data/TD-TC-026505.step1.purchase.json; step 2: test_data/TD-TC-026505.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026506 |  | PASS | step 1: test_data/TD-TC-026506.step1.purchase.json; step 2: test_data/TD-TC-026506.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026507 |  | PASS | step 1: test_data/TD-TC-026507.step1.purchase.json; step 2: test_data/TD-TC-026507.step2.timeout-reversal.json; step 3: test_data/TD-TC-026507.step3.timeout-reversal.json; step 4: test_data/TD-TC-026507.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026508 |  | PASS | step 1: test_data/TD-TC-026508.step1.purchase.json; step 2: test_data/TD-TC-026508.step2.reversal.json; step 3: test_data/TD-TC-026508.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026509 |  | PASS | step 1: test_data/TD-TC-026509.step1.purchase.json; step 2: test_data/TD-TC-026509.step2.timeout-reversal.json; step 3: test_data/TD-TC-026509.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026510 |  | PASS | step 1: test_data/TD-TC-026510.step1.purchase.json; step 2: test_data/TD-TC-026510.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026513 |  | PASS | test_data/TD-TC-026513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026514 |  | PASS | test_data/TD-TC-026514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-026516 |  | PASS | test_data/TD-TC-026516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026387 |  | PASS | test_data/TD-TC-026387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026388 |  | PASS | test_data/TD-TC-026388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026390 |  | PASS | test_data/TD-TC-026390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026391 |  | PASS | test_data/TD-TC-026391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026392 |  | PASS | test_data/TD-TC-026392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026394 |  | PASS | test_data/TD-TC-026394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026395 |  | PASS | test_data/TD-TC-026395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026399 |  | PASS | test_data/TD-TC-026399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026400 |  | PASS | test_data/TD-TC-026400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026401 |  | PASS | test_data/TD-TC-026401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026402 |  | PASS | test_data/TD-TC-026402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026403 |  | PASS | test_data/TD-TC-026403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026404 |  | PASS | test_data/TD-TC-026404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026405 |  | PASS | step 1: test_data/TD-TC-026405.step1.purchase.json; step 2: test_data/TD-TC-026405.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026406 |  | PASS | step 1: test_data/TD-TC-026406.step1.purchase.json; step 2: test_data/TD-TC-026406.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026407 |  | PASS | step 1: test_data/TD-TC-026407.step1.purchase.json; step 2: test_data/TD-TC-026407.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026408 |  | PASS | step 1: test_data/TD-TC-026408.step1.purchase.json; step 2: test_data/TD-TC-026408.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026409 |  | PASS | step 1: test_data/TD-TC-026409.step1.purchase.json; step 2: test_data/TD-TC-026409.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026410 |  | PASS | step 1: test_data/TD-TC-026410.step1.purchase.json; step 2: test_data/TD-TC-026410.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026411 |  | PASS | step 1: test_data/TD-TC-026411.step1.purchase.json; step 2: test_data/TD-TC-026411.step2.timeout-reversal.json; step 3: test_data/TD-TC-026411.step3.timeout-reversal.json; step 4: test_data/TD-TC-026411.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026412 |  | PASS | step 1: test_data/TD-TC-026412.step1.purchase.json; step 2: test_data/TD-TC-026412.step2.reversal.json; step 3: test_data/TD-TC-026412.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026413 |  | PASS | step 1: test_data/TD-TC-026413.step1.purchase.json; step 2: test_data/TD-TC-026413.step2.timeout-reversal.json; step 3: test_data/TD-TC-026413.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026414 |  | PASS | step 1: test_data/TD-TC-026414.step1.purchase.json; step 2: test_data/TD-TC-026414.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026418 |  | PASS | test_data/TD-TC-026418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026420 |  | PASS | test_data/TD-TC-026420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026421 |  | PASS | test_data/TD-TC-026421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026422 |  | PASS | test_data/TD-TC-026422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026454 |  | PASS | test_data/TD-TC-026454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026455 |  | PASS | test_data/TD-TC-026455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026457 |  | PASS | test_data/TD-TC-026457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026458 |  | PASS | test_data/TD-TC-026458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026459 |  | PASS | test_data/TD-TC-026459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026461 |  | PASS | test_data/TD-TC-026461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026462 |  | PASS | test_data/TD-TC-026462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026466 |  | PASS | test_data/TD-TC-026466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026467 |  | PASS | test_data/TD-TC-026467.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026468 |  | PASS | test_data/TD-TC-026468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026469 |  | PASS | test_data/TD-TC-026469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026470 |  | PASS | step 1: test_data/TD-TC-026470.step1.purchase.json; step 2: test_data/TD-TC-026470.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026471 |  | PASS | step 1: test_data/TD-TC-026471.step1.purchase.json; step 2: test_data/TD-TC-026471.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026472 |  | PASS | step 1: test_data/TD-TC-026472.step1.purchase.json; step 2: test_data/TD-TC-026472.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026473 |  | PASS | step 1: test_data/TD-TC-026473.step1.purchase.json; step 2: test_data/TD-TC-026473.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026474 |  | PASS | step 1: test_data/TD-TC-026474.step1.purchase.json; step 2: test_data/TD-TC-026474.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026475 |  | PASS | step 1: test_data/TD-TC-026475.step1.purchase.json; step 2: test_data/TD-TC-026475.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026476 |  | PASS | step 1: test_data/TD-TC-026476.step1.purchase.json; step 2: test_data/TD-TC-026476.step2.timeout-reversal.json; step 3: test_data/TD-TC-026476.step3.timeout-reversal.json; step 4: test_data/TD-TC-026476.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026477 |  | PASS | step 1: test_data/TD-TC-026477.step1.purchase.json; step 2: test_data/TD-TC-026477.step2.reversal.json; step 3: test_data/TD-TC-026477.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026478 |  | PASS | step 1: test_data/TD-TC-026478.step1.purchase.json; step 2: test_data/TD-TC-026478.step2.timeout-reversal.json; step 3: test_data/TD-TC-026478.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026479 |  | PASS | step 1: test_data/TD-TC-026479.step1.purchase.json; step 2: test_data/TD-TC-026479.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026482 |  | PASS | test_data/TD-TC-026482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026483 |  | PASS | test_data/TD-TC-026483.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL | business_scenario | request | TC-026485 |  | PASS | test_data/TD-TC-026485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026677 |  | PASS | test_data/TD-TC-026677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026678 |  | PASS | test_data/TD-TC-026678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026679 |  | PASS | step 1: test_data/TD-TC-026679.step1.return.json; step 2: test_data/TD-TC-026679.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026680 |  | PASS | step 1: test_data/TD-TC-026680.step1.return.json; step 2: test_data/TD-TC-026680.step2.void-return.json; step 3: test_data/TD-TC-026680.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026681 |  | PASS | step 1: test_data/TD-TC-026681.step1.return.json; step 2: test_data/TD-TC-026681.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026682 |  | PASS | test_data/TD-TC-026682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026695 |  | PASS | test_data/TD-TC-026695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026696 |  | PASS | test_data/TD-TC-026696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026697 |  | PASS | step 1: test_data/TD-TC-026697.step1.return.json; step 2: test_data/TD-TC-026697.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026698 |  | PASS | step 1: test_data/TD-TC-026698.step1.return.json; step 2: test_data/TD-TC-026698.step2.void-return.json; step 3: test_data/TD-TC-026698.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026699 |  | PASS | step 1: test_data/TD-TC-026699.step1.return.json; step 2: test_data/TD-TC-026699.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026700 |  | PASS | test_data/TD-TC-026700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026657 |  | PASS | test_data/TD-TC-026657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026658 |  | PASS | test_data/TD-TC-026658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026659 |  | PASS | step 1: test_data/TD-TC-026659.step1.return.json; step 2: test_data/TD-TC-026659.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026660 |  | PASS | step 1: test_data/TD-TC-026660.step1.return.json; step 2: test_data/TD-TC-026660.step2.void-return.json; step 3: test_data/TD-TC-026660.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026661 |  | PASS | step 1: test_data/TD-TC-026661.step1.return.json; step 2: test_data/TD-TC-026661.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026662 |  | PASS | test_data/TD-TC-026662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026724 |  | PASS | test_data/TD-TC-026724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026725 |  | PASS | test_data/TD-TC-026725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT | business_scenario | request | TC-026728 |  | PASS | test_data/TD-TC-026728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-026664 |  | PASS | test_data/TD-TC-026664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-026665 |  | PASS | test_data/TD-TC-026665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-026666 |  | PASS | step 1: test_data/TD-TC-026666.step1.return.json; step 2: test_data/TD-TC-026666.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-026667 |  | PASS | step 1: test_data/TD-TC-026667.step1.return.json; step 2: test_data/TD-TC-026667.step2.void-return.json; step 3: test_data/TD-TC-026667.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-026668 |  | PASS | step 1: test_data/TD-TC-026668.step1.return.json; step 2: test_data/TD-TC-026668.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-026669 |  | PASS | test_data/TD-TC-026669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK | business_scenario | request | TC-026689 |  | PASS | test_data/TD-TC-026689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK | business_scenario | request | TC-026690 |  | PASS | test_data/TD-TC-026690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK | business_scenario | request | TC-026691 |  | PASS | step 1: test_data/TD-TC-026691.step1.return.json; step 2: test_data/TD-TC-026691.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK | business_scenario | request | TC-026692 |  | PASS | step 1: test_data/TD-TC-026692.step1.return.json; step 2: test_data/TD-TC-026692.step2.void-return.json; step 3: test_data/TD-TC-026692.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK | business_scenario | request | TC-026693 |  | PASS | step 1: test_data/TD-TC-026693.step1.return.json; step 2: test_data/TD-TC-026693.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK | business_scenario | request | TC-026694 |  | PASS | test_data/TD-TC-026694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE | business_scenario | request | TC-026671 |  | PASS | test_data/TD-TC-026671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE | business_scenario | request | TC-026672 |  | PASS | test_data/TD-TC-026672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE | business_scenario | request | TC-026673 |  | PASS | step 1: test_data/TD-TC-026673.step1.return.json; step 2: test_data/TD-TC-026673.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE | business_scenario | request | TC-026674 |  | PASS | step 1: test_data/TD-TC-026674.step1.return.json; step 2: test_data/TD-TC-026674.step2.void-return.json; step 3: test_data/TD-TC-026674.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE | business_scenario | request | TC-026675 |  | PASS | step 1: test_data/TD-TC-026675.step1.return.json; step 2: test_data/TD-TC-026675.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL | business_scenario | request | TC-026683 |  | PASS | test_data/TD-TC-026683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL | business_scenario | request | TC-026684 |  | PASS | test_data/TD-TC-026684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL | business_scenario | request | TC-026685 |  | PASS | step 1: test_data/TD-TC-026685.step1.return.json; step 2: test_data/TD-TC-026685.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL | business_scenario | request | TC-026686 |  | PASS | step 1: test_data/TD-TC-026686.step1.return.json; step 2: test_data/TD-TC-026686.step2.void-return.json; step 3: test_data/TD-TC-026686.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL | business_scenario | request | TC-026687 |  | PASS | step 1: test_data/TD-TC-026687.step1.return.json; step 2: test_data/TD-TC-026687.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL | business_scenario | request | TC-026688 |  | PASS | test_data/TD-TC-026688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9CDFAC2A | BUYPASS ATL105 Optum Proprietary | TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-9CDFAC2A — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Optum Proprietary
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026707** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe — TC-026707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026707.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026708** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe — TC-026708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026708.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026709** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe — TC-026709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026709.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-026709.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026709.step2.totals.json`
  - **TC-026710** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe — TC-026710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026710.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026719** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device — TC-026719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026719.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026720** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device — TC-026720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026720.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026721** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device — TC-026721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026721.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-026721.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026721.step2.totals.json`
  - **TC-026722** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device — TC-026722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026722.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026715** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback — TC-026715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026715.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026716** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback — TC-026716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026716.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026717** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback — TC-026717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026717.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-026717.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026717.step2.totals.json`
  - **TC-026718** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback — TC-026718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026718.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026701** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe — TC-026701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026701.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026702** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe — TC-026702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026702.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026703** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe — TC-026703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026703.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-026703.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026703.step2.totals.json`
  - **TC-026704** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe — TC-026704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026704.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026705** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe — TC-026705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026705.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026706** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe — TC-026706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026706.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026711** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed — TC-026711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026711.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026712** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed — TC-026712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026712.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026713** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed — TC-026713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026713.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-026713.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026713.step2.totals.json`
  - **TC-026714** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed — TC-026714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026714.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026599** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026599.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026600** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026600.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026601** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026601.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026601.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026601.step2.completion.json`
  - **TC-026602** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026602.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026602.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026602.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026602.step3.reversal.json`
  - **TC-026603** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026603.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026603.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026603.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026603.step3.timeout-reversal.json`
  - **TC-026604** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026604.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026604.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026604.step2.completion.json`
  - **TC-026605** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026605.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026605.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026605.step2.completion.json`
  - **TC-026606** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026606.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026606.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026606.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026606.step3.totals.json`
  - **TC-026607** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026607.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026607.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026607.step2.totals.json`
  - **TC-026608** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026608.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026608.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026608.step2.completion.json`
  - **TC-026609** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe — TC-026609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026632** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026632.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026633** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026633.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026634** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026634.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026634.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026634.step2.completion.json`
  - **TC-026635** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026635.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026635.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026635.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026635.step3.reversal.json`
  - **TC-026636** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026636.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026636.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026636.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026636.step3.timeout-reversal.json`
  - **TC-026637** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026637.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026637.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026637.step2.completion.json`
  - **TC-026638** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026638.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026638.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026638.step2.completion.json`
  - **TC-026639** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026639.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026639.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026639.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026639.step3.totals.json`
  - **TC-026640** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026640.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026640.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026640.step2.totals.json`
  - **TC-026641** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026641.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026641.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026641.step2.completion.json`
  - **TC-026642** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-026642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026642.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026560** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026560.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026561** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026561.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026562** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026562.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026562.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026562.step2.completion.json`
  - **TC-026563** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026563.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026563.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026563.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026563.step3.reversal.json`
  - **TC-026564** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026564.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026564.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026564.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026564.step3.timeout-reversal.json`
  - **TC-026565** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026565.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026565.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026565.step2.completion.json`
  - **TC-026566** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026566.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026566.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026566.step2.completion.json`
  - **TC-026567** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026567.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026567.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026567.step2.completion.json`
  - **TC-026568** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026568.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026568.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026568.step2.completion.json`
  - **TC-026569** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026569.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026569.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026569.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026569.step3.totals.json`
  - **TC-026570** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026570.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026570.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026570.step2.totals.json`
  - **TC-026571** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026571.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026572** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip — TC-026572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026572.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026572.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026572.step2.completion.json`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026574** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026574.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026575** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026575.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026576** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026576.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026576.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026576.step2.completion.json`
  - **TC-026577** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026577.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026577.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026577.step3.reversal.json`
  - **TC-026578** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026578.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026578.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026578.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026578.step3.timeout-reversal.json`
  - **TC-026579** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026579.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026579.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026579.step2.completion.json`
  - **TC-026580** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026580.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026580.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026580.step2.completion.json`
  - **TC-026581** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026581.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026581.step2.completion.json`
  - **TC-026582** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026582.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026582.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026582.step2.completion.json`
  - **TC-026583** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026583.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026583.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026583.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026583.step3.totals.json`
  - **TC-026584** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026584.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026584.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026584.step2.totals.json`
  - **TC-026585** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026585.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026586** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip — TC-026586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026586.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026586.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026586.step2.completion.json`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026621** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026622** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026622.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026623** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026623.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026623.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026623.step2.completion.json`
  - **TC-026624** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026624.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026624.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026624.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026624.step3.reversal.json`
  - **TC-026625** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026625.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026625.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026625.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026625.step3.timeout-reversal.json`
  - **TC-026626** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026626.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026626.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026626.step2.completion.json`
  - **TC-026627** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026627.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026627.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026627.step2.completion.json`
  - **TC-026628** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026628.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026628.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026628.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026628.step3.totals.json`
  - **TC-026629** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026629.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026629.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026629.step2.totals.json`
  - **TC-026630** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026630.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026630.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026630.step2.completion.json`
  - **TC-026631** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback — TC-026631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026631.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026588** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026588.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026589** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026589.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026590** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026590.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026590.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026590.step2.completion.json`
  - **TC-026591** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026591.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026591.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026591.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026591.step3.reversal.json`
  - **TC-026592** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026592.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026592.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026592.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026592.step3.timeout-reversal.json`
  - **TC-026593** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026593.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026593.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026593.step2.completion.json`
  - **TC-026594** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026594.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026594.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026594.step2.completion.json`
  - **TC-026595** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026595.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026595.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026595.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026595.step3.totals.json`
  - **TC-026596** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026596.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026596.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026596.step2.totals.json`
  - **TC-026597** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe — TC-026597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026597.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026597.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026597.step2.completion.json`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026610** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026610.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026611** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026611.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026612** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026612.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026612.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026612.step2.completion.json`
  - **TC-026613** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026613.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026613.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026613.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026613.step3.reversal.json`
  - **TC-026614** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026614.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026614.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026614.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026614.step3.timeout-reversal.json`
  - **TC-026615** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026615.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026615.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026615.step2.completion.json`
  - **TC-026616** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026616.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026616.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026616.step2.completion.json`
  - **TC-026617** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026617.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026617.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026617.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026617.step3.totals.json`
  - **TC-026618** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026618.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026618.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026618.step2.totals.json`
  - **TC-026619** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026619.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026619.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026619.step2.completion.json`
  - **TC-026620** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed — TC-026620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026620.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026643** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026643.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026644** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026644.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026645** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026645.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-026645.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-026645.step2.completion.json`
  - **TC-026646** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026646.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-026646.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-026646.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026646.step3.totals.json`
  - **TC-026647** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026647.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-026647.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026647.step2.totals.json`
  - **TC-026648** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026648.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-026648.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-026648.step2.completion.json`
  - **TC-026649** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026649.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026650** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026650.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026651** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026651.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026652** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026652.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026653** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026653.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026654** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026654.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026655** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026655.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026656** — BUYPASS ATL105 Optum Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-026656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026656.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026549** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026549.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026550** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026550.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026551** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026551.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026551.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-026551.step2.moto-reversal.json`
  - **TC-026552** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026552.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026552.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026552.step2.timeout-reversal.json`
  - **TC-026553** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026553.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026553.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026553.step2.timeout-reversal.json`
  - **TC-026554** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026554.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026554.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026554.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026554.step3.moto-purchase.json`
  - **TC-026555** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026555.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026555.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-026555.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026555.step3.totals.json`
  - **TC-026556** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026556.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026556.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026556.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026556.step3.totals.json`
  - **TC-026557** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026557.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-026557.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026557.step2.totals.json`
  - **TC-026558** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026558.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026559** — BUYPASS ATL105 Optum Proprietary Mail/Phone Purchase – Manual / Keyed — TC-026559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026559.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026423** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026423.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026424** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026424.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026426** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026426.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026427** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026427.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026428** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026428.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026430** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026430.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026431** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026431.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026435** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026435.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026436** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026436.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026437** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026437.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026438** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026438.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026438.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026438.step2.reversal.json`
  - **TC-026439** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026439.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026439.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026439.step2.timeout-reversal.json`
  - **TC-026440** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026440.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026440.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026440.step2.void.json`
  - **TC-026441** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026441.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026441.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026441.step2.timeout-reversal.json`
  - **TC-026442** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026442.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026442.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026442.step2.split-tender.json`
  - **TC-026443** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026443.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026443.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026443.step2.timeout-reversal.json`
  - **TC-026444** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026444.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026444.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026444.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026444.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026444.step4.timeout-reversal.json`
  - **TC-026445** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026445.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026445.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026445.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026445.step3.totals.json`
  - **TC-026446** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026446.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026446.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026446.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026446.step3.totals.json`
  - **TC-026447** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026447.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026447.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026447.step2.totals.json`
  - **TC-026450** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026450.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026451** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026451.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026453** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-026453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026453.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026517** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026517.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026518** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026518.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026520** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026520.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026521** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026521.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026522** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026522.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026524** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026524.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026525** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026525.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026529** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026529.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026530** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026530.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026531** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026531.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026532** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026532.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026533** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026533.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026533.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026533.step2.reversal.json`
  - **TC-026534** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026534.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026534.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026534.step2.timeout-reversal.json`
  - **TC-026535** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026535.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026535.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026535.step2.void.json`
  - **TC-026536** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026536.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026536.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026536.step2.timeout-reversal.json`
  - **TC-026537** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026537.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026537.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026537.step2.split-tender.json`
  - **TC-026538** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026538.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026538.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026538.step2.timeout-reversal.json`
  - **TC-026539** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026539.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026539.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026539.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026539.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026539.step4.timeout-reversal.json`
  - **TC-026540** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026540.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026540.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026540.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026540.step3.totals.json`
  - **TC-026541** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026541.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026541.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026541.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026541.step3.totals.json`
  - **TC-026542** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026542.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026542.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026542.step2.totals.json`
  - **TC-026545** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026545.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026546** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026546.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026548** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-026548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026548.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026322** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026322.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026323** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026323.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026325** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026325.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026326** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026326.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026327** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026327.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026329** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026329.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026330** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026330.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026334** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026334.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026335** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026335.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026336** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026336.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026337** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026337.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026339** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026339.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026339.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026339.step2.reversal.json`
  - **TC-026340** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026340.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026340.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026340.step2.timeout-reversal.json`
  - **TC-026341** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026341.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026341.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026341.step2.void.json`
  - **TC-026342** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026342.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026342.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026342.step2.timeout-reversal.json`
  - **TC-026343** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026343.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026343.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026343.step2.split-tender.json`
  - **TC-026344** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026344.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026344.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026344.step2.timeout-reversal.json`
  - **TC-026345** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026345.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026345.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026345.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026345.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026345.step4.timeout-reversal.json`
  - **TC-026346** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026346.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026346.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026346.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026346.step3.totals.json`
  - **TC-026347** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026347.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026347.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026347.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026347.step3.totals.json`
  - **TC-026348** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026348.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026348.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026348.step2.totals.json`
  - **TC-026352** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026352.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026354** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026354.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026727** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026727.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026729** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip — TC-026729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026729.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026355** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026355.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026356** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026356.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026358** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026358.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026359** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026359.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026360** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026360.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026362** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026362.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026363** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026363.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026367** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026367.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026368** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026368.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026369** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026369.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026371** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026371.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026371.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026371.step2.reversal.json`
  - **TC-026372** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026372.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026372.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026372.step2.timeout-reversal.json`
  - **TC-026373** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026373.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026373.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026373.step2.void.json`
  - **TC-026374** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026374.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026374.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026374.step2.timeout-reversal.json`
  - **TC-026375** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026375.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026375.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026375.step2.split-tender.json`
  - **TC-026376** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026376.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026376.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026376.step2.timeout-reversal.json`
  - **TC-026377** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026377.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026377.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026377.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026377.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026377.step4.timeout-reversal.json`
  - **TC-026378** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026378.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026378.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026378.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026378.step3.totals.json`
  - **TC-026379** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026379.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026379.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026379.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026379.step3.totals.json`
  - **TC-026380** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026380.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026380.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026380.step2.totals.json`
  - **TC-026384** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026384.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026386** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026386.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026726** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip — TC-026726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026726.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026486** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026486.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026487** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026487.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026489** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026489.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026490** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026490.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026491** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026491.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026493** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026493.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026494** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026494.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026498** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026498.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026499** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026499.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026500** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026500.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026501** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026501.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026501.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026501.step2.reversal.json`
  - **TC-026502** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026502.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026502.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026502.step2.timeout-reversal.json`
  - **TC-026503** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026503.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026503.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026503.step2.void.json`
  - **TC-026504** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026504.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026504.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026504.step2.timeout-reversal.json`
  - **TC-026505** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026505.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026505.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026505.step2.split-tender.json`
  - **TC-026506** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026506.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026506.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026506.step2.timeout-reversal.json`
  - **TC-026507** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026507.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026507.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026507.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026507.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026507.step4.timeout-reversal.json`
  - **TC-026508** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026508.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026508.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026508.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026508.step3.totals.json`
  - **TC-026509** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026509.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026509.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026509.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026509.step3.totals.json`
  - **TC-026510** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026510.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026510.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026510.step2.totals.json`
  - **TC-026513** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026514** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026514.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026516** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback — TC-026516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026516.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026387** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026387.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026388** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026388.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026390** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026390.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026391** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026391.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026392** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026392.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026394** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026394.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026395** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026395.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026399** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026399.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026400** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026400.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026401** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026401.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026402** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026402.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026403** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026403.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026404** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026404.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026405** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026405.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026405.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026405.step2.reversal.json`
  - **TC-026406** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026406.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026406.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026406.step2.timeout-reversal.json`
  - **TC-026407** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026407.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026407.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026407.step2.void.json`
  - **TC-026408** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026408.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026408.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026408.step2.timeout-reversal.json`
  - **TC-026409** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026409.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026409.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026409.step2.split-tender.json`
  - **TC-026410** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026410.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026410.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026410.step2.timeout-reversal.json`
  - **TC-026411** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026411.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026411.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026411.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026411.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026411.step4.timeout-reversal.json`
  - **TC-026412** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026412.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026412.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026412.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026412.step3.totals.json`
  - **TC-026413** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026413.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026413.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026413.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026413.step3.totals.json`
  - **TC-026414** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026414.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026414.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026414.step2.totals.json`
  - **TC-026418** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026418.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026420** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026420.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026421** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026421.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026422** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe — TC-026422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026422.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026454** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026454.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026455** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026455.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026457** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026457.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026458** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026458.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026459** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026459.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026461** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026461.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026462** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026462.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026466** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026466.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026467** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026467.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026468** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026468.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026469** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026469.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026470** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026470.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026470.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026470.step2.reversal.json`
  - **TC-026471** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026471.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026471.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026471.step2.timeout-reversal.json`
  - **TC-026472** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026472.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026472.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026472.step2.void.json`
  - **TC-026473** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026473.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026473.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026473.step2.timeout-reversal.json`
  - **TC-026474** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026474.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026474.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026474.step2.split-tender.json`
  - **TC-026475** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026475.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026475.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026475.step2.timeout-reversal.json`
  - **TC-026476** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026476.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026476.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026476.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026476.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026476.step4.timeout-reversal.json`
  - **TC-026477** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026477.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026477.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026477.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026477.step3.totals.json`
  - **TC-026478** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026478.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026478.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026478.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026478.step3.totals.json`
  - **TC-026479** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026479.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026479.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026479.step2.totals.json`
  - **TC-026482** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026482.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026483** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026483.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026485** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed — TC-026485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026485.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026677** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-026677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026677.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026678** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-026678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026678.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026679** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-026679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026679.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026679.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026679.step2.void-return.json`
  - **TC-026680** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-026680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026680.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026680.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026680.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026680.step3.totals.json`
  - **TC-026681** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-026681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026681.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026681.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026681.step2.totals.json`
  - **TC-026682** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-026682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026682.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026695** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-026695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026695.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026696** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-026696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026696.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026697** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-026697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026697.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026697.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026697.step2.void-return.json`
  - **TC-026698** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-026698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026698.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026698.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026698.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026698.step3.totals.json`
  - **TC-026699** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-026699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026699.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026699.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026699.step2.totals.json`
  - **TC-026700** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-026700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026700.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026657** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026657.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026658** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026658.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026659** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026659.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026659.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026659.step2.void-return.json`
  - **TC-026660** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026660.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026660.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026660.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026660.step3.totals.json`
  - **TC-026661** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026661.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026661.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026661.step2.totals.json`
  - **TC-026662** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026662.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026724** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026724.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-026725** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026725.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-026728** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip — TC-026728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026728.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026664** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip — TC-026664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026664.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026665** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip — TC-026665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026665.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026666** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip — TC-026666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026666.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026666.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026666.step2.void-return.json`
  - **TC-026667** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip — TC-026667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026667.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026667.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026667.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026667.step3.totals.json`
  - **TC-026668** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip — TC-026668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026668.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026668.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026668.step2.totals.json`
  - **TC-026669** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip — TC-026669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026669.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026689** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback — TC-026689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026689.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026690** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback — TC-026690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026690.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026691** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback — TC-026691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026691.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026691.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026691.step2.void-return.json`
  - **TC-026692** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback — TC-026692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026692.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026692.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026692.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026692.step3.totals.json`
  - **TC-026693** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback — TC-026693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026693.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026693.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026693.step2.totals.json`
  - **TC-026694** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback — TC-026694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026694.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026671** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe — TC-026671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026671.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026672** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe — TC-026672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026672.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026673** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe — TC-026673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026673.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026673.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026673.step2.void-return.json`
  - **TC-026674** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe — TC-026674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026674.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026674.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026674.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026674.step3.totals.json`
  - **TC-026675** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe — TC-026675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026675.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026675.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026675.step2.totals.json`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026683** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed — TC-026683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026683.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026684** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed — TC-026684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026684.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026685** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed — TC-026685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026685.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026685.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026685.step2.void-return.json`
  - **TC-026686** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed — TC-026686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026686.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026686.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026686.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026686.step3.totals.json`
  - **TC-026687** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed — TC-026687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026687.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026687.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026687.step2.totals.json`
  - **TC-026688** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed — TC-026688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026688.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-OPTUM-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Optum Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
