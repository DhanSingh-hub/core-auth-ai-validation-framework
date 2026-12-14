# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-a08bf1bf82` · Filter `full-atl105` · Selection `{"network": ["TEXACO"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:39:55.521411+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:39:57.027159+00:00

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
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008157 |  | PASS | test_data/TD-TC-008157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008158 |  | PASS | test_data/TD-TC-008158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008159 |  | PASS | step 1: test_data/TD-TC-008159.step1.account-verification.json; step 2: test_data/TD-TC-008159.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008160 |  | PASS | test_data/TD-TC-008160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008169 |  | PASS | test_data/TD-TC-008169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008170 |  | PASS | test_data/TD-TC-008170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008171 |  | PASS | step 1: test_data/TD-TC-008171.step1.account-verification.json; step 2: test_data/TD-TC-008171.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008172 |  | PASS | test_data/TD-TC-008172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-008165 |  | PASS | test_data/TD-TC-008165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-008166 |  | PASS | test_data/TD-TC-008166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-008167 |  | PASS | step 1: test_data/TD-TC-008167.step1.account-verification.json; step 2: test_data/TD-TC-008167.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-008168 |  | PASS | test_data/TD-TC-008168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-008151 |  | PASS | test_data/TD-TC-008151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-008152 |  | PASS | test_data/TD-TC-008152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-008153 |  | PASS | step 1: test_data/TD-TC-008153.step1.account-verification.json; step 2: test_data/TD-TC-008153.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-008154 |  | PASS | test_data/TD-TC-008154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-008155 |  | PASS | test_data/TD-TC-008155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-008156 |  | PASS | test_data/TD-TC-008156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-008161 |  | PASS | test_data/TD-TC-008161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-008162 |  | PASS | test_data/TD-TC-008162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-008163 |  | PASS | step 1: test_data/TD-TC-008163.step1.account-verification.json; step 2: test_data/TD-TC-008163.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-008164 |  | PASS | test_data/TD-TC-008164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008049 |  | PASS | test_data/TD-TC-008049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008050 |  | PASS | test_data/TD-TC-008050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008051 |  | PASS | step 1: test_data/TD-TC-008051.step1.auth-only.json; step 2: test_data/TD-TC-008051.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008052 |  | PASS | step 1: test_data/TD-TC-008052.step1.auth-only.json; step 2: test_data/TD-TC-008052.step2.completion.json; step 3: test_data/TD-TC-008052.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008053 |  | PASS | step 1: test_data/TD-TC-008053.step1.auth-only.json; step 2: test_data/TD-TC-008053.step2.completion.json; step 3: test_data/TD-TC-008053.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008054 |  | PASS | step 1: test_data/TD-TC-008054.step1.auth-only.json; step 2: test_data/TD-TC-008054.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008055 |  | PASS | step 1: test_data/TD-TC-008055.step1.auth-only.json; step 2: test_data/TD-TC-008055.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008056 |  | PASS | step 1: test_data/TD-TC-008056.step1.auth-only.json; step 2: test_data/TD-TC-008056.step2.completion.json; step 3: test_data/TD-TC-008056.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008057 |  | PASS | step 1: test_data/TD-TC-008057.step1.auth-only.json; step 2: test_data/TD-TC-008057.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008058 |  | PASS | step 1: test_data/TD-TC-008058.step1.auth-only.json; step 2: test_data/TD-TC-008058.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008059 |  | PASS | test_data/TD-TC-008059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008082 |  | PASS | test_data/TD-TC-008082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008083 |  | PASS | test_data/TD-TC-008083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008084 |  | PASS | step 1: test_data/TD-TC-008084.step1.auth-only.json; step 2: test_data/TD-TC-008084.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008085 |  | PASS | step 1: test_data/TD-TC-008085.step1.auth-only.json; step 2: test_data/TD-TC-008085.step2.completion.json; step 3: test_data/TD-TC-008085.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008086 |  | PASS | step 1: test_data/TD-TC-008086.step1.auth-only.json; step 2: test_data/TD-TC-008086.step2.completion.json; step 3: test_data/TD-TC-008086.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008087 |  | PASS | step 1: test_data/TD-TC-008087.step1.auth-only.json; step 2: test_data/TD-TC-008087.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008088 |  | PASS | step 1: test_data/TD-TC-008088.step1.auth-only.json; step 2: test_data/TD-TC-008088.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008089 |  | PASS | step 1: test_data/TD-TC-008089.step1.auth-only.json; step 2: test_data/TD-TC-008089.step2.completion.json; step 3: test_data/TD-TC-008089.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008090 |  | PASS | step 1: test_data/TD-TC-008090.step1.auth-only.json; step 2: test_data/TD-TC-008090.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008091 |  | PASS | step 1: test_data/TD-TC-008091.step1.auth-only.json; step 2: test_data/TD-TC-008091.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008092 |  | PASS | test_data/TD-TC-008092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008010 |  | PASS | test_data/TD-TC-008010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008011 |  | PASS | test_data/TD-TC-008011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008012 |  | PASS | step 1: test_data/TD-TC-008012.step1.auth-only.json; step 2: test_data/TD-TC-008012.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008013 |  | PASS | step 1: test_data/TD-TC-008013.step1.auth-only.json; step 2: test_data/TD-TC-008013.step2.completion.json; step 3: test_data/TD-TC-008013.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008014 |  | PASS | step 1: test_data/TD-TC-008014.step1.auth-only.json; step 2: test_data/TD-TC-008014.step2.completion.json; step 3: test_data/TD-TC-008014.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008015 |  | PASS | step 1: test_data/TD-TC-008015.step1.auth-only.json; step 2: test_data/TD-TC-008015.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008016 |  | PASS | step 1: test_data/TD-TC-008016.step1.auth-only.json; step 2: test_data/TD-TC-008016.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008017 |  | PASS | step 1: test_data/TD-TC-008017.step1.auth-only.json; step 2: test_data/TD-TC-008017.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008018 |  | PASS | step 1: test_data/TD-TC-008018.step1.auth-only.json; step 2: test_data/TD-TC-008018.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008019 |  | PASS | step 1: test_data/TD-TC-008019.step1.auth-only.json; step 2: test_data/TD-TC-008019.step2.completion.json; step 3: test_data/TD-TC-008019.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008020 |  | PASS | step 1: test_data/TD-TC-008020.step1.auth-only.json; step 2: test_data/TD-TC-008020.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008021 |  | PASS | test_data/TD-TC-008021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-008022 |  | PASS | step 1: test_data/TD-TC-008022.step1.auth-only.json; step 2: test_data/TD-TC-008022.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008024 |  | PASS | test_data/TD-TC-008024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008025 |  | PASS | test_data/TD-TC-008025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008026 |  | PASS | step 1: test_data/TD-TC-008026.step1.auth-only.json; step 2: test_data/TD-TC-008026.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008027 |  | PASS | step 1: test_data/TD-TC-008027.step1.auth-only.json; step 2: test_data/TD-TC-008027.step2.completion.json; step 3: test_data/TD-TC-008027.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008028 |  | PASS | step 1: test_data/TD-TC-008028.step1.auth-only.json; step 2: test_data/TD-TC-008028.step2.completion.json; step 3: test_data/TD-TC-008028.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008029 |  | PASS | step 1: test_data/TD-TC-008029.step1.auth-only.json; step 2: test_data/TD-TC-008029.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008030 |  | PASS | step 1: test_data/TD-TC-008030.step1.auth-only.json; step 2: test_data/TD-TC-008030.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008031 |  | PASS | step 1: test_data/TD-TC-008031.step1.auth-only.json; step 2: test_data/TD-TC-008031.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008032 |  | PASS | step 1: test_data/TD-TC-008032.step1.auth-only.json; step 2: test_data/TD-TC-008032.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008033 |  | PASS | step 1: test_data/TD-TC-008033.step1.auth-only.json; step 2: test_data/TD-TC-008033.step2.completion.json; step 3: test_data/TD-TC-008033.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008034 |  | PASS | step 1: test_data/TD-TC-008034.step1.auth-only.json; step 2: test_data/TD-TC-008034.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008035 |  | PASS | test_data/TD-TC-008035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-008036 |  | PASS | step 1: test_data/TD-TC-008036.step1.auth-only.json; step 2: test_data/TD-TC-008036.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008071 |  | PASS | test_data/TD-TC-008071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008072 |  | PASS | test_data/TD-TC-008072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008073 |  | PASS | step 1: test_data/TD-TC-008073.step1.auth-only.json; step 2: test_data/TD-TC-008073.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008074 |  | PASS | step 1: test_data/TD-TC-008074.step1.auth-only.json; step 2: test_data/TD-TC-008074.step2.completion.json; step 3: test_data/TD-TC-008074.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008075 |  | PASS | step 1: test_data/TD-TC-008075.step1.auth-only.json; step 2: test_data/TD-TC-008075.step2.completion.json; step 3: test_data/TD-TC-008075.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008076 |  | PASS | step 1: test_data/TD-TC-008076.step1.auth-only.json; step 2: test_data/TD-TC-008076.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008077 |  | PASS | step 1: test_data/TD-TC-008077.step1.auth-only.json; step 2: test_data/TD-TC-008077.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008078 |  | PASS | step 1: test_data/TD-TC-008078.step1.auth-only.json; step 2: test_data/TD-TC-008078.step2.completion.json; step 3: test_data/TD-TC-008078.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008079 |  | PASS | step 1: test_data/TD-TC-008079.step1.auth-only.json; step 2: test_data/TD-TC-008079.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008080 |  | PASS | step 1: test_data/TD-TC-008080.step1.auth-only.json; step 2: test_data/TD-TC-008080.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-008081 |  | PASS | test_data/TD-TC-008081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008038 |  | PASS | test_data/TD-TC-008038.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008039 |  | PASS | test_data/TD-TC-008039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008040 |  | PASS | step 1: test_data/TD-TC-008040.step1.auth-only.json; step 2: test_data/TD-TC-008040.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008041 |  | PASS | step 1: test_data/TD-TC-008041.step1.auth-only.json; step 2: test_data/TD-TC-008041.step2.completion.json; step 3: test_data/TD-TC-008041.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008042 |  | PASS | step 1: test_data/TD-TC-008042.step1.auth-only.json; step 2: test_data/TD-TC-008042.step2.completion.json; step 3: test_data/TD-TC-008042.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008043 |  | PASS | step 1: test_data/TD-TC-008043.step1.auth-only.json; step 2: test_data/TD-TC-008043.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008044 |  | PASS | step 1: test_data/TD-TC-008044.step1.auth-only.json; step 2: test_data/TD-TC-008044.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008045 |  | PASS | step 1: test_data/TD-TC-008045.step1.auth-only.json; step 2: test_data/TD-TC-008045.step2.completion.json; step 3: test_data/TD-TC-008045.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008046 |  | PASS | step 1: test_data/TD-TC-008046.step1.auth-only.json; step 2: test_data/TD-TC-008046.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008047 |  | PASS | step 1: test_data/TD-TC-008047.step1.auth-only.json; step 2: test_data/TD-TC-008047.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008060 |  | PASS | test_data/TD-TC-008060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008061 |  | PASS | test_data/TD-TC-008061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008062 |  | PASS | step 1: test_data/TD-TC-008062.step1.auth-only.json; step 2: test_data/TD-TC-008062.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008063 |  | PASS | step 1: test_data/TD-TC-008063.step1.auth-only.json; step 2: test_data/TD-TC-008063.step2.completion.json; step 3: test_data/TD-TC-008063.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008064 |  | PASS | step 1: test_data/TD-TC-008064.step1.auth-only.json; step 2: test_data/TD-TC-008064.step2.completion.json; step 3: test_data/TD-TC-008064.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008065 |  | PASS | step 1: test_data/TD-TC-008065.step1.auth-only.json; step 2: test_data/TD-TC-008065.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008066 |  | PASS | step 1: test_data/TD-TC-008066.step1.auth-only.json; step 2: test_data/TD-TC-008066.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008067 |  | PASS | step 1: test_data/TD-TC-008067.step1.auth-only.json; step 2: test_data/TD-TC-008067.step2.completion.json; step 3: test_data/TD-TC-008067.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008068 |  | PASS | step 1: test_data/TD-TC-008068.step1.auth-only.json; step 2: test_data/TD-TC-008068.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008069 |  | PASS | step 1: test_data/TD-TC-008069.step1.auth-only.json; step 2: test_data/TD-TC-008069.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL | business_scenario | request | TC-008070 |  | PASS | test_data/TD-TC-008070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008093 |  | PASS | test_data/TD-TC-008093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008094 |  | PASS | test_data/TD-TC-008094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008095 |  | PASS | step 1: test_data/TD-TC-008095.step1.moto-auth-only.json; step 2: test_data/TD-TC-008095.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008096 |  | PASS | step 1: test_data/TD-TC-008096.step1.moto-auth-only.json; step 2: test_data/TD-TC-008096.step2.completion.json; step 3: test_data/TD-TC-008096.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008097 |  | PASS | step 1: test_data/TD-TC-008097.step1.moto-auth-only.json; step 2: test_data/TD-TC-008097.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008098 |  | PASS | step 1: test_data/TD-TC-008098.step1.moto-auth-only.json; step 2: test_data/TD-TC-008098.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008099 |  | PASS | test_data/TD-TC-008099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008100 |  | PASS | test_data/TD-TC-008100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008101 |  | PASS | test_data/TD-TC-008101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008102 |  | PASS | test_data/TD-TC-008102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008103 |  | PASS | test_data/TD-TC-008103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008104 |  | PASS | test_data/TD-TC-008104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008105 |  | PASS | test_data/TD-TC-008105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-008106 |  | PASS | test_data/TD-TC-008106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-007999 |  | PASS | test_data/TD-TC-007999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008000 |  | PASS | test_data/TD-TC-008000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008001 |  | PASS | step 1: test_data/TD-TC-008001.step1.moto-purchase.json; step 2: test_data/TD-TC-008001.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008002 |  | PASS | step 1: test_data/TD-TC-008002.step1.moto-purchase.json; step 2: test_data/TD-TC-008002.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008003 |  | PASS | step 1: test_data/TD-TC-008003.step1.moto-purchase.json; step 2: test_data/TD-TC-008003.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008004 |  | PASS | step 1: test_data/TD-TC-008004.step1.moto-purchase.json; step 2: test_data/TD-TC-008004.step2.timeout-reversal.json; step 3: test_data/TD-TC-008004.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008005 |  | PASS | step 1: test_data/TD-TC-008005.step1.moto-purchase.json; step 2: test_data/TD-TC-008005.step2.moto-reversal.json; step 3: test_data/TD-TC-008005.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008006 |  | PASS | step 1: test_data/TD-TC-008006.step1.moto-purchase.json; step 2: test_data/TD-TC-008006.step2.timeout-reversal.json; step 3: test_data/TD-TC-008006.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008007 |  | PASS | step 1: test_data/TD-TC-008007.step1.moto-purchase.json; step 2: test_data/TD-TC-008007.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008008 |  | PASS | test_data/TD-TC-008008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-008009 |  | PASS | test_data/TD-TC-008009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007873 |  | PASS | test_data/TD-TC-007873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007874 |  | PASS | test_data/TD-TC-007874.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007876 |  | PASS | test_data/TD-TC-007876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007877 |  | PASS | test_data/TD-TC-007877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007878 |  | PASS | test_data/TD-TC-007878.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007880 |  | PASS | test_data/TD-TC-007880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007881 |  | PASS | test_data/TD-TC-007881.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007885 |  | PASS | test_data/TD-TC-007885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007886 |  | PASS | test_data/TD-TC-007886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007887 |  | PASS | test_data/TD-TC-007887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007888 |  | PASS | step 1: test_data/TD-TC-007888.step1.purchase.json; step 2: test_data/TD-TC-007888.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007889 |  | PASS | step 1: test_data/TD-TC-007889.step1.purchase.json; step 2: test_data/TD-TC-007889.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007890 |  | PASS | step 1: test_data/TD-TC-007890.step1.purchase.json; step 2: test_data/TD-TC-007890.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007891 |  | PASS | step 1: test_data/TD-TC-007891.step1.purchase.json; step 2: test_data/TD-TC-007891.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007892 |  | PASS | step 1: test_data/TD-TC-007892.step1.purchase.json; step 2: test_data/TD-TC-007892.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007893 |  | PASS | step 1: test_data/TD-TC-007893.step1.purchase.json; step 2: test_data/TD-TC-007893.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007894 |  | PASS | step 1: test_data/TD-TC-007894.step1.purchase.json; step 2: test_data/TD-TC-007894.step2.timeout-reversal.json; step 3: test_data/TD-TC-007894.step3.timeout-reversal.json; step 4: test_data/TD-TC-007894.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007895 |  | PASS | step 1: test_data/TD-TC-007895.step1.purchase.json; step 2: test_data/TD-TC-007895.step2.reversal.json; step 3: test_data/TD-TC-007895.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007896 |  | PASS | step 1: test_data/TD-TC-007896.step1.purchase.json; step 2: test_data/TD-TC-007896.step2.timeout-reversal.json; step 3: test_data/TD-TC-007896.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007897 |  | PASS | step 1: test_data/TD-TC-007897.step1.purchase.json; step 2: test_data/TD-TC-007897.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007900 |  | PASS | test_data/TD-TC-007900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007901 |  | PASS | test_data/TD-TC-007901.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-007903 |  | PASS | test_data/TD-TC-007903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007967 |  | PASS | test_data/TD-TC-007967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007968 |  | PASS | test_data/TD-TC-007968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007970 |  | PASS | test_data/TD-TC-007970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007971 |  | PASS | test_data/TD-TC-007971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007972 |  | PASS | test_data/TD-TC-007972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007974 |  | PASS | test_data/TD-TC-007974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007975 |  | PASS | test_data/TD-TC-007975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007979 |  | PASS | test_data/TD-TC-007979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007980 |  | PASS | test_data/TD-TC-007980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007981 |  | PASS | test_data/TD-TC-007981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007982 |  | PASS | test_data/TD-TC-007982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007983 |  | PASS | step 1: test_data/TD-TC-007983.step1.purchase.json; step 2: test_data/TD-TC-007983.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007984 |  | PASS | step 1: test_data/TD-TC-007984.step1.purchase.json; step 2: test_data/TD-TC-007984.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007985 |  | PASS | step 1: test_data/TD-TC-007985.step1.purchase.json; step 2: test_data/TD-TC-007985.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007986 |  | PASS | step 1: test_data/TD-TC-007986.step1.purchase.json; step 2: test_data/TD-TC-007986.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007987 |  | PASS | step 1: test_data/TD-TC-007987.step1.purchase.json; step 2: test_data/TD-TC-007987.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007988 |  | PASS | step 1: test_data/TD-TC-007988.step1.purchase.json; step 2: test_data/TD-TC-007988.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007989 |  | PASS | step 1: test_data/TD-TC-007989.step1.purchase.json; step 2: test_data/TD-TC-007989.step2.timeout-reversal.json; step 3: test_data/TD-TC-007989.step3.timeout-reversal.json; step 4: test_data/TD-TC-007989.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007990 |  | PASS | step 1: test_data/TD-TC-007990.step1.purchase.json; step 2: test_data/TD-TC-007990.step2.reversal.json; step 3: test_data/TD-TC-007990.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007991 |  | PASS | step 1: test_data/TD-TC-007991.step1.purchase.json; step 2: test_data/TD-TC-007991.step2.timeout-reversal.json; step 3: test_data/TD-TC-007991.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007992 |  | PASS | step 1: test_data/TD-TC-007992.step1.purchase.json; step 2: test_data/TD-TC-007992.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007995 |  | PASS | test_data/TD-TC-007995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007996 |  | PASS | test_data/TD-TC-007996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-007998 |  | PASS | test_data/TD-TC-007998.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007772 |  | PASS | test_data/TD-TC-007772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007773 |  | PASS | test_data/TD-TC-007773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007775 |  | PASS | test_data/TD-TC-007775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007776 |  | PASS | test_data/TD-TC-007776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007777 |  | PASS | test_data/TD-TC-007777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007779 |  | PASS | test_data/TD-TC-007779.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007780 |  | PASS | test_data/TD-TC-007780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007784 |  | PASS | test_data/TD-TC-007784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007785 |  | PASS | test_data/TD-TC-007785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007786 |  | PASS | test_data/TD-TC-007786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007787 |  | PASS | test_data/TD-TC-007787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007789 |  | PASS | step 1: test_data/TD-TC-007789.step1.purchase.json; step 2: test_data/TD-TC-007789.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007790 |  | PASS | step 1: test_data/TD-TC-007790.step1.purchase.json; step 2: test_data/TD-TC-007790.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007791 |  | PASS | step 1: test_data/TD-TC-007791.step1.purchase.json; step 2: test_data/TD-TC-007791.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007792 |  | PASS | step 1: test_data/TD-TC-007792.step1.purchase.json; step 2: test_data/TD-TC-007792.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007793 |  | PASS | step 1: test_data/TD-TC-007793.step1.purchase.json; step 2: test_data/TD-TC-007793.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007794 |  | PASS | step 1: test_data/TD-TC-007794.step1.purchase.json; step 2: test_data/TD-TC-007794.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007795 |  | PASS | step 1: test_data/TD-TC-007795.step1.purchase.json; step 2: test_data/TD-TC-007795.step2.timeout-reversal.json; step 3: test_data/TD-TC-007795.step3.timeout-reversal.json; step 4: test_data/TD-TC-007795.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007796 |  | PASS | step 1: test_data/TD-TC-007796.step1.purchase.json; step 2: test_data/TD-TC-007796.step2.reversal.json; step 3: test_data/TD-TC-007796.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007797 |  | PASS | step 1: test_data/TD-TC-007797.step1.purchase.json; step 2: test_data/TD-TC-007797.step2.timeout-reversal.json; step 3: test_data/TD-TC-007797.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007798 |  | PASS | step 1: test_data/TD-TC-007798.step1.purchase.json; step 2: test_data/TD-TC-007798.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007802 |  | PASS | test_data/TD-TC-007802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-007804 |  | PASS | test_data/TD-TC-007804.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT | business_scenario | request | TC-008177 |  | PASS | test_data/TD-TC-008177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-008179 |  | PASS | test_data/TD-TC-008179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007805 |  | PASS | test_data/TD-TC-007805.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007806 |  | PASS | test_data/TD-TC-007806.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007808 |  | PASS | test_data/TD-TC-007808.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007809 |  | PASS | test_data/TD-TC-007809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007810 |  | PASS | test_data/TD-TC-007810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007812 |  | PASS | test_data/TD-TC-007812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007813 |  | PASS | test_data/TD-TC-007813.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007817 |  | PASS | test_data/TD-TC-007817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007818 |  | PASS | test_data/TD-TC-007818.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007819 |  | PASS | test_data/TD-TC-007819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007821 |  | PASS | step 1: test_data/TD-TC-007821.step1.purchase.json; step 2: test_data/TD-TC-007821.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007822 |  | PASS | step 1: test_data/TD-TC-007822.step1.purchase.json; step 2: test_data/TD-TC-007822.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007823 |  | PASS | step 1: test_data/TD-TC-007823.step1.purchase.json; step 2: test_data/TD-TC-007823.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007824 |  | PASS | step 1: test_data/TD-TC-007824.step1.purchase.json; step 2: test_data/TD-TC-007824.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007825 |  | PASS | step 1: test_data/TD-TC-007825.step1.purchase.json; step 2: test_data/TD-TC-007825.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007826 |  | PASS | step 1: test_data/TD-TC-007826.step1.purchase.json; step 2: test_data/TD-TC-007826.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007827 |  | PASS | step 1: test_data/TD-TC-007827.step1.purchase.json; step 2: test_data/TD-TC-007827.step2.timeout-reversal.json; step 3: test_data/TD-TC-007827.step3.timeout-reversal.json; step 4: test_data/TD-TC-007827.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007828 |  | PASS | step 1: test_data/TD-TC-007828.step1.purchase.json; step 2: test_data/TD-TC-007828.step2.reversal.json; step 3: test_data/TD-TC-007828.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007829 |  | PASS | step 1: test_data/TD-TC-007829.step1.purchase.json; step 2: test_data/TD-TC-007829.step2.timeout-reversal.json; step 3: test_data/TD-TC-007829.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007830 |  | PASS | step 1: test_data/TD-TC-007830.step1.purchase.json; step 2: test_data/TD-TC-007830.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007834 |  | PASS | test_data/TD-TC-007834.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-007836 |  | PASS | test_data/TD-TC-007836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-008176 |  | PASS | test_data/TD-TC-008176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007936 |  | PASS | test_data/TD-TC-007936.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007937 |  | PASS | test_data/TD-TC-007937.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007939 |  | PASS | test_data/TD-TC-007939.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007940 |  | PASS | test_data/TD-TC-007940.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007941 |  | PASS | test_data/TD-TC-007941.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007943 |  | PASS | test_data/TD-TC-007943.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007944 |  | PASS | test_data/TD-TC-007944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007948 |  | PASS | test_data/TD-TC-007948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007949 |  | PASS | test_data/TD-TC-007949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007950 |  | PASS | test_data/TD-TC-007950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007951 |  | PASS | step 1: test_data/TD-TC-007951.step1.purchase.json; step 2: test_data/TD-TC-007951.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007952 |  | PASS | step 1: test_data/TD-TC-007952.step1.purchase.json; step 2: test_data/TD-TC-007952.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007953 |  | PASS | step 1: test_data/TD-TC-007953.step1.purchase.json; step 2: test_data/TD-TC-007953.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007954 |  | PASS | step 1: test_data/TD-TC-007954.step1.purchase.json; step 2: test_data/TD-TC-007954.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007955 |  | PASS | step 1: test_data/TD-TC-007955.step1.purchase.json; step 2: test_data/TD-TC-007955.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007956 |  | PASS | step 1: test_data/TD-TC-007956.step1.purchase.json; step 2: test_data/TD-TC-007956.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007957 |  | PASS | step 1: test_data/TD-TC-007957.step1.purchase.json; step 2: test_data/TD-TC-007957.step2.timeout-reversal.json; step 3: test_data/TD-TC-007957.step3.timeout-reversal.json; step 4: test_data/TD-TC-007957.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007958 |  | PASS | step 1: test_data/TD-TC-007958.step1.purchase.json; step 2: test_data/TD-TC-007958.step2.reversal.json; step 3: test_data/TD-TC-007958.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007959 |  | PASS | step 1: test_data/TD-TC-007959.step1.purchase.json; step 2: test_data/TD-TC-007959.step2.timeout-reversal.json; step 3: test_data/TD-TC-007959.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007960 |  | PASS | step 1: test_data/TD-TC-007960.step1.purchase.json; step 2: test_data/TD-TC-007960.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007963 |  | PASS | test_data/TD-TC-007963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007964 |  | PASS | test_data/TD-TC-007964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-007966 |  | PASS | test_data/TD-TC-007966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007837 |  | PASS | test_data/TD-TC-007837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007838 |  | PASS | test_data/TD-TC-007838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007840 |  | PASS | test_data/TD-TC-007840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007841 |  | PASS | test_data/TD-TC-007841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007842 |  | PASS | test_data/TD-TC-007842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007844 |  | PASS | test_data/TD-TC-007844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007845 |  | PASS | test_data/TD-TC-007845.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007849 |  | PASS | test_data/TD-TC-007849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007850 |  | PASS | test_data/TD-TC-007850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007851 |  | PASS | test_data/TD-TC-007851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007852 |  | PASS | test_data/TD-TC-007852.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007853 |  | PASS | test_data/TD-TC-007853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007854 |  | PASS | test_data/TD-TC-007854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007855 |  | PASS | step 1: test_data/TD-TC-007855.step1.purchase.json; step 2: test_data/TD-TC-007855.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007856 |  | PASS | step 1: test_data/TD-TC-007856.step1.purchase.json; step 2: test_data/TD-TC-007856.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007857 |  | PASS | step 1: test_data/TD-TC-007857.step1.purchase.json; step 2: test_data/TD-TC-007857.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007858 |  | PASS | step 1: test_data/TD-TC-007858.step1.purchase.json; step 2: test_data/TD-TC-007858.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007859 |  | PASS | step 1: test_data/TD-TC-007859.step1.purchase.json; step 2: test_data/TD-TC-007859.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007860 |  | PASS | step 1: test_data/TD-TC-007860.step1.purchase.json; step 2: test_data/TD-TC-007860.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007861 |  | PASS | step 1: test_data/TD-TC-007861.step1.purchase.json; step 2: test_data/TD-TC-007861.step2.timeout-reversal.json; step 3: test_data/TD-TC-007861.step3.timeout-reversal.json; step 4: test_data/TD-TC-007861.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007862 |  | PASS | step 1: test_data/TD-TC-007862.step1.purchase.json; step 2: test_data/TD-TC-007862.step2.reversal.json; step 3: test_data/TD-TC-007862.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007863 |  | PASS | step 1: test_data/TD-TC-007863.step1.purchase.json; step 2: test_data/TD-TC-007863.step2.timeout-reversal.json; step 3: test_data/TD-TC-007863.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007864 |  | PASS | step 1: test_data/TD-TC-007864.step1.purchase.json; step 2: test_data/TD-TC-007864.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007868 |  | PASS | test_data/TD-TC-007868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007870 |  | PASS | test_data/TD-TC-007870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007871 |  | PASS | test_data/TD-TC-007871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-007872 |  | PASS | test_data/TD-TC-007872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007904 |  | PASS | test_data/TD-TC-007904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007905 |  | PASS | test_data/TD-TC-007905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007907 |  | PASS | test_data/TD-TC-007907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007908 |  | PASS | test_data/TD-TC-007908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007909 |  | PASS | test_data/TD-TC-007909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007911 |  | PASS | test_data/TD-TC-007911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007912 |  | PASS | test_data/TD-TC-007912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007916 |  | PASS | test_data/TD-TC-007916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007917 |  | PASS | test_data/TD-TC-007917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007918 |  | PASS | test_data/TD-TC-007918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007919 |  | PASS | test_data/TD-TC-007919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007920 |  | PASS | step 1: test_data/TD-TC-007920.step1.purchase.json; step 2: test_data/TD-TC-007920.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007921 |  | PASS | step 1: test_data/TD-TC-007921.step1.purchase.json; step 2: test_data/TD-TC-007921.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007922 |  | PASS | step 1: test_data/TD-TC-007922.step1.purchase.json; step 2: test_data/TD-TC-007922.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007923 |  | PASS | step 1: test_data/TD-TC-007923.step1.purchase.json; step 2: test_data/TD-TC-007923.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007924 |  | PASS | step 1: test_data/TD-TC-007924.step1.purchase.json; step 2: test_data/TD-TC-007924.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007925 |  | PASS | step 1: test_data/TD-TC-007925.step1.purchase.json; step 2: test_data/TD-TC-007925.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007926 |  | PASS | step 1: test_data/TD-TC-007926.step1.purchase.json; step 2: test_data/TD-TC-007926.step2.timeout-reversal.json; step 3: test_data/TD-TC-007926.step3.timeout-reversal.json; step 4: test_data/TD-TC-007926.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007927 |  | PASS | step 1: test_data/TD-TC-007927.step1.purchase.json; step 2: test_data/TD-TC-007927.step2.reversal.json; step 3: test_data/TD-TC-007927.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007928 |  | PASS | step 1: test_data/TD-TC-007928.step1.purchase.json; step 2: test_data/TD-TC-007928.step2.timeout-reversal.json; step 3: test_data/TD-TC-007928.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007929 |  | PASS | step 1: test_data/TD-TC-007929.step1.purchase.json; step 2: test_data/TD-TC-007929.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007932 |  | PASS | test_data/TD-TC-007932.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007933 |  | PASS | test_data/TD-TC-007933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL | business_scenario | request | TC-007935 |  | PASS | test_data/TD-TC-007935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008127 |  | PASS | test_data/TD-TC-008127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008128 |  | PASS | test_data/TD-TC-008128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008129 |  | PASS | step 1: test_data/TD-TC-008129.step1.return.json; step 2: test_data/TD-TC-008129.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008130 |  | PASS | step 1: test_data/TD-TC-008130.step1.return.json; step 2: test_data/TD-TC-008130.step2.void-return.json; step 3: test_data/TD-TC-008130.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008131 |  | PASS | step 1: test_data/TD-TC-008131.step1.return.json; step 2: test_data/TD-TC-008131.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008132 |  | PASS | test_data/TD-TC-008132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008145 |  | PASS | test_data/TD-TC-008145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008146 |  | PASS | test_data/TD-TC-008146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008147 |  | PASS | step 1: test_data/TD-TC-008147.step1.return.json; step 2: test_data/TD-TC-008147.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008148 |  | PASS | step 1: test_data/TD-TC-008148.step1.return.json; step 2: test_data/TD-TC-008148.step2.void-return.json; step 3: test_data/TD-TC-008148.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008149 |  | PASS | step 1: test_data/TD-TC-008149.step1.return.json; step 2: test_data/TD-TC-008149.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008150 |  | PASS | test_data/TD-TC-008150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008107 |  | PASS | test_data/TD-TC-008107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008108 |  | PASS | test_data/TD-TC-008108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008109 |  | PASS | step 1: test_data/TD-TC-008109.step1.return.json; step 2: test_data/TD-TC-008109.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008110 |  | PASS | step 1: test_data/TD-TC-008110.step1.return.json; step 2: test_data/TD-TC-008110.step2.void-return.json; step 3: test_data/TD-TC-008110.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008111 |  | PASS | step 1: test_data/TD-TC-008111.step1.return.json; step 2: test_data/TD-TC-008111.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008112 |  | PASS | test_data/TD-TC-008112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008174 |  | PASS | test_data/TD-TC-008174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008175 |  | PASS | test_data/TD-TC-008175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT | business_scenario | request | TC-008178 |  | PASS | test_data/TD-TC-008178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-008114 |  | PASS | test_data/TD-TC-008114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-008115 |  | PASS | test_data/TD-TC-008115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-008116 |  | PASS | step 1: test_data/TD-TC-008116.step1.return.json; step 2: test_data/TD-TC-008116.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-008117 |  | PASS | step 1: test_data/TD-TC-008117.step1.return.json; step 2: test_data/TD-TC-008117.step2.void-return.json; step 3: test_data/TD-TC-008117.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-008118 |  | PASS | step 1: test_data/TD-TC-008118.step1.return.json; step 2: test_data/TD-TC-008118.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-008119 |  | PASS | test_data/TD-TC-008119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK | business_scenario | request | TC-008139 |  | PASS | test_data/TD-TC-008139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK | business_scenario | request | TC-008140 |  | PASS | test_data/TD-TC-008140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK | business_scenario | request | TC-008141 |  | PASS | step 1: test_data/TD-TC-008141.step1.return.json; step 2: test_data/TD-TC-008141.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK | business_scenario | request | TC-008142 |  | PASS | step 1: test_data/TD-TC-008142.step1.return.json; step 2: test_data/TD-TC-008142.step2.void-return.json; step 3: test_data/TD-TC-008142.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK | business_scenario | request | TC-008143 |  | PASS | step 1: test_data/TD-TC-008143.step1.return.json; step 2: test_data/TD-TC-008143.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK | business_scenario | request | TC-008144 |  | PASS | test_data/TD-TC-008144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE | business_scenario | request | TC-008121 |  | PASS | test_data/TD-TC-008121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE | business_scenario | request | TC-008122 |  | PASS | test_data/TD-TC-008122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE | business_scenario | request | TC-008123 |  | PASS | step 1: test_data/TD-TC-008123.step1.return.json; step 2: test_data/TD-TC-008123.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE | business_scenario | request | TC-008124 |  | PASS | step 1: test_data/TD-TC-008124.step1.return.json; step 2: test_data/TD-TC-008124.step2.void-return.json; step 3: test_data/TD-TC-008124.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE | business_scenario | request | TC-008125 |  | PASS | step 1: test_data/TD-TC-008125.step1.return.json; step 2: test_data/TD-TC-008125.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL | business_scenario | request | TC-008133 |  | PASS | test_data/TD-TC-008133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL | business_scenario | request | TC-008134 |  | PASS | test_data/TD-TC-008134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL | business_scenario | request | TC-008135 |  | PASS | step 1: test_data/TD-TC-008135.step1.return.json; step 2: test_data/TD-TC-008135.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL | business_scenario | request | TC-008136 |  | PASS | step 1: test_data/TD-TC-008136.step1.return.json; step 2: test_data/TD-TC-008136.step2.void-return.json; step 3: test_data/TD-TC-008136.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL | business_scenario | request | TC-008137 |  | PASS | step 1: test_data/TD-TC-008137.step1.return.json; step 2: test_data/TD-TC-008137.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL | business_scenario | request | TC-008138 |  | PASS | test_data/TD-TC-008138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-D35A50A2 | BUYPASS ATL105 Texaco Proprietary | TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-D35A50A2 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Texaco Proprietary
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008157** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe — TC-008157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008157.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008158** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe — TC-008158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008158.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008159** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe — TC-008159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008159.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-008159.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008159.step2.totals.json`
  - **TC-008160** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe — TC-008160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008160.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008169** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device — TC-008169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008169.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008170** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device — TC-008170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008170.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008171** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device — TC-008171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008171.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-008171.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008171.step2.totals.json`
  - **TC-008172** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device — TC-008172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008172.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008165** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback — TC-008165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008165.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008166** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback — TC-008166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008166.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008167** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback — TC-008167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008167.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-008167.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008167.step2.totals.json`
  - **TC-008168** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback — TC-008168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008168.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008151** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe — TC-008151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008151.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008152** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe — TC-008152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008152.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008153** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe — TC-008153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008153.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-008153.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008153.step2.totals.json`
  - **TC-008154** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe — TC-008154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008154.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008155** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe — TC-008155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008155.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008156** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe — TC-008156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008156.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008161** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed — TC-008161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008161.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008162** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed — TC-008162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008163** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed — TC-008163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008163.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-008163.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008163.step2.totals.json`
  - **TC-008164** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed — TC-008164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008164.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008049** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008049.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008050** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008050.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008051.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008051.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008051.step2.completion.json`
  - **TC-008052** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008052.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008052.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008052.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008052.step3.reversal.json`
  - **TC-008053** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008053.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008053.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008053.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008053.step3.timeout-reversal.json`
  - **TC-008054** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008054.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008054.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008054.step2.completion.json`
  - **TC-008055** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008055.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008055.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008055.step2.completion.json`
  - **TC-008056** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008056.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008056.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008056.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008056.step3.totals.json`
  - **TC-008057** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008057.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008057.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008057.step2.totals.json`
  - **TC-008058** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008058.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008058.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008058.step2.completion.json`
  - **TC-008059** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe — TC-008059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008059.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008082** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008083** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008083.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008084** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008084.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008084.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008084.step2.completion.json`
  - **TC-008085** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008085.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008085.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008085.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008085.step3.reversal.json`
  - **TC-008086** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008086.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008086.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008086.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008086.step3.timeout-reversal.json`
  - **TC-008087** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008087.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008087.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008087.step2.completion.json`
  - **TC-008088** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008088.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008088.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008088.step2.completion.json`
  - **TC-008089** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008089.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008089.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008089.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008089.step3.totals.json`
  - **TC-008090** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008090.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008090.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008090.step2.totals.json`
  - **TC-008091** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008091.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008091.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008091.step2.completion.json`
  - **TC-008092** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-008092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008092.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008010** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008010.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008011** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008011.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008012** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008012.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008012.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008012.step2.completion.json`
  - **TC-008013** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008013.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008013.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008013.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008013.step3.reversal.json`
  - **TC-008014** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008014.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008014.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008014.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008014.step3.timeout-reversal.json`
  - **TC-008015** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008015.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008015.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008015.step2.completion.json`
  - **TC-008016** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008016.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008016.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008016.step2.completion.json`
  - **TC-008017** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008017.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008017.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008017.step2.completion.json`
  - **TC-008018** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008018.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008018.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008018.step2.completion.json`
  - **TC-008019** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008019.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008019.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008019.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008019.step3.totals.json`
  - **TC-008020** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008020.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008020.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008020.step2.totals.json`
  - **TC-008021** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008021.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008022** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip — TC-008022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008022.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008022.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008022.step2.completion.json`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008024** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008024.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008025** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008025.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008026** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008026.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008026.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008026.step2.completion.json`
  - **TC-008027** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008027.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008027.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008027.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008027.step3.reversal.json`
  - **TC-008028** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008028.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008028.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008028.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008028.step3.timeout-reversal.json`
  - **TC-008029** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008029.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008029.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008029.step2.completion.json`
  - **TC-008030** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008030.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008030.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008030.step2.completion.json`
  - **TC-008031** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008031.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008031.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008031.step2.completion.json`
  - **TC-008032** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008032.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008032.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008032.step2.completion.json`
  - **TC-008033** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008033.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008033.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008033.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008033.step3.totals.json`
  - **TC-008034** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008034.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008034.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008034.step2.totals.json`
  - **TC-008035** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008035.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008036** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip — TC-008036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008036.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008036.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008036.step2.completion.json`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008071** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008071.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008072** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008072.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008073** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008073.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008073.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008073.step2.completion.json`
  - **TC-008074** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008074.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008074.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008074.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008074.step3.reversal.json`
  - **TC-008075** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008075.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008075.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008075.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008075.step3.timeout-reversal.json`
  - **TC-008076** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008076.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008076.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008076.step2.completion.json`
  - **TC-008077** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008077.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008077.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008077.step2.completion.json`
  - **TC-008078** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008078.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008078.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008078.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008078.step3.totals.json`
  - **TC-008079** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008079.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008079.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008079.step2.totals.json`
  - **TC-008080** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008080.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008080.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008080.step2.completion.json`
  - **TC-008081** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback — TC-008081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008081.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008038** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008038.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008039** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008039.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008040** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008040.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008040.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008040.step2.completion.json`
  - **TC-008041** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008041.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008041.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008041.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008041.step3.reversal.json`
  - **TC-008042** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008042.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008042.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008042.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008042.step3.timeout-reversal.json`
  - **TC-008043** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008043.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008043.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008043.step2.completion.json`
  - **TC-008044** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008044.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008044.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008044.step2.completion.json`
  - **TC-008045** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008045.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008045.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008045.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008045.step3.totals.json`
  - **TC-008046** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008046.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008046.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008046.step2.totals.json`
  - **TC-008047** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe — TC-008047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008047.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008047.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008047.step2.completion.json`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008060** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008060.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008061** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008061.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008062** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008062.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008062.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008062.step2.completion.json`
  - **TC-008063** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008063.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008063.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008063.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008063.step3.reversal.json`
  - **TC-008064** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008064.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008064.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008064.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008064.step3.timeout-reversal.json`
  - **TC-008065** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008065.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008065.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008065.step2.completion.json`
  - **TC-008066** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008066.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008066.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008066.step2.completion.json`
  - **TC-008067** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008067.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008067.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008067.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008067.step3.totals.json`
  - **TC-008068** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008068.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008068.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008068.step2.totals.json`
  - **TC-008069** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008069.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008069.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008069.step2.completion.json`
  - **TC-008070** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed — TC-008070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008070.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008093** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008093.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008094** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008094.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008095** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008095.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-008095.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-008095.step2.completion.json`
  - **TC-008096** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008096.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-008096.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-008096.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008096.step3.totals.json`
  - **TC-008097** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008097.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-008097.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008097.step2.totals.json`
  - **TC-008098** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008098.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-008098.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-008098.step2.completion.json`
  - **TC-008099** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008099.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008100** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008100.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008101** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008101.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008102** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008102.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008103** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008103.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008104** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008104.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008105** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008105.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008106** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-008106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008106.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007999** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-007999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007999.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008000** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008000.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008001** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008001.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008001.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-008001.step2.moto-reversal.json`
  - **TC-008002** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008002.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008002.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008002.step2.timeout-reversal.json`
  - **TC-008003** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008003.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008003.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008003.step2.timeout-reversal.json`
  - **TC-008004** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008004.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008004.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008004.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008004.step3.moto-purchase.json`
  - **TC-008005** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008005.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008005.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-008005.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008005.step3.totals.json`
  - **TC-008006** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008006.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008006.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008006.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008006.step3.totals.json`
  - **TC-008007** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008007.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-008007.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008007.step2.totals.json`
  - **TC-008008** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008008.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008009** — BUYPASS ATL105 Texaco Proprietary Mail/Phone Purchase – Manual / Keyed — TC-008009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008009.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007873** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007873.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007874** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007874.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007876** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007876.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007877** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007877.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007878** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007878.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007880** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007880.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007881** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007881.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007885** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007885.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007886** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007886.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007887** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007887.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007888** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007888.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007888.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007888.step2.reversal.json`
  - **TC-007889** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007889.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007889.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007889.step2.timeout-reversal.json`
  - **TC-007890** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007890.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007890.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007890.step2.void.json`
  - **TC-007891** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007891.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007891.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007891.step2.timeout-reversal.json`
  - **TC-007892** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007892.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007892.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007892.step2.split-tender.json`
  - **TC-007893** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007893.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007893.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007893.step2.timeout-reversal.json`
  - **TC-007894** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007894.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007894.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007894.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007894.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007894.step4.timeout-reversal.json`
  - **TC-007895** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007895.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007895.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007895.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007895.step3.totals.json`
  - **TC-007896** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007896.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007896.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007896.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007896.step3.totals.json`
  - **TC-007897** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007897.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007897.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007897.step2.totals.json`
  - **TC-007900** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007900.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007901** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007901.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007903** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-007903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007903.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007967** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007967.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007968** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007968.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007970** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007970.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007971** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007971.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007972** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007972.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007974** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007974.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007975** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007975.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007979** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007979.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007980** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007980.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007981** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007981.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007982** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007982.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007983** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007983.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007983.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007983.step2.reversal.json`
  - **TC-007984** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007984.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007984.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007984.step2.timeout-reversal.json`
  - **TC-007985** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007985.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007985.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007985.step2.void.json`
  - **TC-007986** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007986.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007986.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007986.step2.timeout-reversal.json`
  - **TC-007987** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007987.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007987.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007987.step2.split-tender.json`
  - **TC-007988** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007988.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007988.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007988.step2.timeout-reversal.json`
  - **TC-007989** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007989.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007989.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007989.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007989.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007989.step4.timeout-reversal.json`
  - **TC-007990** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007990.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007990.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007990.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007990.step3.totals.json`
  - **TC-007991** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007991.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007991.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007991.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007991.step3.totals.json`
  - **TC-007992** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007992.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007992.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007992.step2.totals.json`
  - **TC-007995** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007995.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007996** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007996.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007998** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-007998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007998.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007772** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007772.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007773** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007773.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007775** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007775.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007776** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007776.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007777** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007777.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007779** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007779.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007780** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007780.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007784** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007784.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007785** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007785.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007786** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007786.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007787** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007787.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007789** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007789.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007789.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007789.step2.reversal.json`
  - **TC-007790** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007790.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007790.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007790.step2.timeout-reversal.json`
  - **TC-007791** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007791.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007791.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007791.step2.void.json`
  - **TC-007792** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007792.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007792.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007792.step2.timeout-reversal.json`
  - **TC-007793** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007793.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007793.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007793.step2.split-tender.json`
  - **TC-007794** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007794.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007794.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007794.step2.timeout-reversal.json`
  - **TC-007795** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007795.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007795.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007795.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007795.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007795.step4.timeout-reversal.json`
  - **TC-007796** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007796.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007796.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007796.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007796.step3.totals.json`
  - **TC-007797** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007797.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007797.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007797.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007797.step3.totals.json`
  - **TC-007798** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007798.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007798.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007798.step2.totals.json`
  - **TC-007802** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007802.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007804** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-007804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007804.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008177** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-008177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008177.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008179** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip — TC-008179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008179.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007805** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007805.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007806** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007806.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007808** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007808.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007809** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007809.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007810** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007810.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007812** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007812.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007813** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007813.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007817** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007817.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007818** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007818.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007819** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007819.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007821** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007821.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007821.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007821.step2.reversal.json`
  - **TC-007822** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007822.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007822.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007822.step2.timeout-reversal.json`
  - **TC-007823** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007823.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007823.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007823.step2.void.json`
  - **TC-007824** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007824.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007824.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007824.step2.timeout-reversal.json`
  - **TC-007825** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007825.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007825.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007825.step2.split-tender.json`
  - **TC-007826** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007826.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007826.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007826.step2.timeout-reversal.json`
  - **TC-007827** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007827.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007827.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007827.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007827.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007827.step4.timeout-reversal.json`
  - **TC-007828** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007828.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007828.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007828.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007828.step3.totals.json`
  - **TC-007829** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007829.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007829.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007829.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007829.step3.totals.json`
  - **TC-007830** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007830.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007830.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007830.step2.totals.json`
  - **TC-007834** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007834.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007836** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-007836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007836.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008176** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip — TC-008176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008176.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007936** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007936.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007937** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007937.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007939** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007939.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007940** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007940.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007941** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007941.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007943** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007943.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007944** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007944.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007948** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007948.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007949** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007949.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007950** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007950.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007951** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007951.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007951.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007951.step2.reversal.json`
  - **TC-007952** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007952.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007952.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007952.step2.timeout-reversal.json`
  - **TC-007953** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007953.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007953.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007953.step2.void.json`
  - **TC-007954** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007954.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007954.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007954.step2.timeout-reversal.json`
  - **TC-007955** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007955.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007955.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007955.step2.split-tender.json`
  - **TC-007956** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007956.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007956.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007956.step2.timeout-reversal.json`
  - **TC-007957** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007957.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007957.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007957.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007957.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007957.step4.timeout-reversal.json`
  - **TC-007958** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007958.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007958.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007958.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007958.step3.totals.json`
  - **TC-007959** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007959.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007959.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007959.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007959.step3.totals.json`
  - **TC-007960** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007960.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007960.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007960.step2.totals.json`
  - **TC-007963** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007963.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007964** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007964.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007966** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback — TC-007966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007966.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007837** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007837.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007838** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007838.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007840** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007840.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007841** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007841.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007842** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007842.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007844** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007844.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007845** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007845.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007849** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007849.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007850** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007850.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007851** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007851.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007852** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007852.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007853** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007853.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007854** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007854.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007855** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007855.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007855.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007855.step2.reversal.json`
  - **TC-007856** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007856.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007856.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007856.step2.timeout-reversal.json`
  - **TC-007857** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007857.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007857.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007857.step2.void.json`
  - **TC-007858** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007858.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007858.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007858.step2.timeout-reversal.json`
  - **TC-007859** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007859.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007859.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007859.step2.split-tender.json`
  - **TC-007860** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007860.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007860.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007860.step2.timeout-reversal.json`
  - **TC-007861** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007861.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007861.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007861.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007861.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007861.step4.timeout-reversal.json`
  - **TC-007862** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007862.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007862.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007862.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007862.step3.totals.json`
  - **TC-007863** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007863.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007863.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007863.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007863.step3.totals.json`
  - **TC-007864** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007864.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007864.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007864.step2.totals.json`
  - **TC-007868** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007868.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007870** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007870.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007871** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007871.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-007872** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe — TC-007872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007872.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-007904** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007905** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007905.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007907** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007907.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007908** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007908.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007909** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007909.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007911** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007911.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007912** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007912.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007916** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007916.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007917** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007917.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007918** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007918.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007919** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007919.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007920** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007920.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007920.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007920.step2.reversal.json`
  - **TC-007921** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007921.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007921.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007921.step2.timeout-reversal.json`
  - **TC-007922** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007922.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007922.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-007922.step2.void.json`
  - **TC-007923** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007923.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007923.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007923.step2.timeout-reversal.json`
  - **TC-007924** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007924.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007924.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-007924.step2.split-tender.json`
  - **TC-007925** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007925.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007925.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007925.step2.timeout-reversal.json`
  - **TC-007926** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007926.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007926.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007926.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007926.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007926.step4.timeout-reversal.json`
  - **TC-007927** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007927.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007927.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-007927.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007927.step3.totals.json`
  - **TC-007928** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007928.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007928.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-007928.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-007928.step3.totals.json`
  - **TC-007929** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007929.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-007929.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-007929.step2.totals.json`
  - **TC-007932** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007932.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007933** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007933.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-007935** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed — TC-007935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-007935.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008127** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-008127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008127.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008128** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-008128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008128.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008129** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-008129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008129.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008129.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008129.step2.void-return.json`
  - **TC-008130** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-008130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008130.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008130.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008130.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008130.step3.totals.json`
  - **TC-008131** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-008131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008131.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008131.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008131.step2.totals.json`
  - **TC-008132** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-008132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008132.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008145** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-008145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008145.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008146** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-008146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008146.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008147** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-008147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008147.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008147.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008147.step2.void-return.json`
  - **TC-008148** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-008148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008148.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008148.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008148.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008148.step3.totals.json`
  - **TC-008149** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-008149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008149.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008149.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008149.step2.totals.json`
  - **TC-008150** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-008150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008150.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008107** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008107.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008108** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008108.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008109** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008109.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008109.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008109.step2.void-return.json`
  - **TC-008110** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008110.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008110.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008110.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008110.step3.totals.json`
  - **TC-008111** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008111.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008111.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008111.step2.totals.json`
  - **TC-008112** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008112.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008174** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008174.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-008175** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008175.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-008178** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip — TC-008178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008178.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008114** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip — TC-008114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008114.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008115** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip — TC-008115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008115.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008116** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip — TC-008116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008116.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008116.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008116.step2.void-return.json`
  - **TC-008117** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip — TC-008117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008117.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008117.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008117.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008117.step3.totals.json`
  - **TC-008118** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip — TC-008118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008118.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008118.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008118.step2.totals.json`
  - **TC-008119** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip — TC-008119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008119.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008139** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback — TC-008139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008139.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008140** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback — TC-008140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008140.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008141** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback — TC-008141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008141.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008141.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008141.step2.void-return.json`
  - **TC-008142** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback — TC-008142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008142.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008142.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008142.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008142.step3.totals.json`
  - **TC-008143** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback — TC-008143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008143.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008143.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008143.step2.totals.json`
  - **TC-008144** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback — TC-008144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008144.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008121** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe — TC-008121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008121.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008122** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe — TC-008122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008122.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008123** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe — TC-008123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008123.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008123.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008123.step2.void-return.json`
  - **TC-008124** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe — TC-008124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008124.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008124.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008124.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008124.step3.totals.json`
  - **TC-008125** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe — TC-008125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008125.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008125.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008125.step2.totals.json`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008133** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed — TC-008133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008133.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008134** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed — TC-008134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008134.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008135** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed — TC-008135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008135.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008135.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008135.step2.void-return.json`
  - **TC-008136** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed — TC-008136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008136.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008136.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008136.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008136.step3.totals.json`
  - **TC-008137** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed — TC-008137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008137.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008137.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008137.step2.totals.json`
  - **TC-008138** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed — TC-008138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008138.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-TEXACO-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Texaco Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
