# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-5aa9a1ff9b` · Filter `full-atl105` · Selection `{"network": ["HSBC_DIRECT"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:06:51.631083+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:06:53.441543+00:00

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
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012303 |  | PASS | test_data/TD-TC-012303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012304 |  | PASS | test_data/TD-TC-012304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012305 |  | PASS | step 1: test_data/TD-TC-012305.step1.account-verification.json; step 2: test_data/TD-TC-012305.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012306 |  | PASS | test_data/TD-TC-012306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-012315 |  | PASS | test_data/TD-TC-012315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-012316 |  | PASS | test_data/TD-TC-012316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-012317 |  | PASS | step 1: test_data/TD-TC-012317.step1.account-verification.json; step 2: test_data/TD-TC-012317.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-012318 |  | PASS | test_data/TD-TC-012318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-012311 |  | PASS | test_data/TD-TC-012311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-012312 |  | PASS | test_data/TD-TC-012312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-012313 |  | PASS | step 1: test_data/TD-TC-012313.step1.account-verification.json; step 2: test_data/TD-TC-012313.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-012314 |  | PASS | test_data/TD-TC-012314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-012297 |  | PASS | test_data/TD-TC-012297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-012298 |  | PASS | test_data/TD-TC-012298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-012299 |  | PASS | step 1: test_data/TD-TC-012299.step1.account-verification.json; step 2: test_data/TD-TC-012299.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-012300 |  | PASS | test_data/TD-TC-012300.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-012301 |  | PASS | test_data/TD-TC-012301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-012302 |  | PASS | test_data/TD-TC-012302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-012307 |  | PASS | test_data/TD-TC-012307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-012308 |  | PASS | test_data/TD-TC-012308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-012309 |  | PASS | step 1: test_data/TD-TC-012309.step1.account-verification.json; step 2: test_data/TD-TC-012309.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-012310 |  | PASS | test_data/TD-TC-012310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012195 |  | PASS | test_data/TD-TC-012195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012196 |  | PASS | test_data/TD-TC-012196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012197 |  | PASS | step 1: test_data/TD-TC-012197.step1.auth-only.json; step 2: test_data/TD-TC-012197.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012198 |  | PASS | step 1: test_data/TD-TC-012198.step1.auth-only.json; step 2: test_data/TD-TC-012198.step2.completion.json; step 3: test_data/TD-TC-012198.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012199 |  | PASS | step 1: test_data/TD-TC-012199.step1.auth-only.json; step 2: test_data/TD-TC-012199.step2.completion.json; step 3: test_data/TD-TC-012199.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012200 |  | PASS | step 1: test_data/TD-TC-012200.step1.auth-only.json; step 2: test_data/TD-TC-012200.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012201 |  | PASS | step 1: test_data/TD-TC-012201.step1.auth-only.json; step 2: test_data/TD-TC-012201.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012202 |  | PASS | step 1: test_data/TD-TC-012202.step1.auth-only.json; step 2: test_data/TD-TC-012202.step2.completion.json; step 3: test_data/TD-TC-012202.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012203 |  | PASS | step 1: test_data/TD-TC-012203.step1.auth-only.json; step 2: test_data/TD-TC-012203.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012204 |  | PASS | step 1: test_data/TD-TC-012204.step1.auth-only.json; step 2: test_data/TD-TC-012204.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012205 |  | PASS | test_data/TD-TC-012205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012228 |  | PASS | test_data/TD-TC-012228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012229 |  | PASS | test_data/TD-TC-012229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012230 |  | PASS | step 1: test_data/TD-TC-012230.step1.auth-only.json; step 2: test_data/TD-TC-012230.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012231 |  | PASS | step 1: test_data/TD-TC-012231.step1.auth-only.json; step 2: test_data/TD-TC-012231.step2.completion.json; step 3: test_data/TD-TC-012231.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012232 |  | PASS | step 1: test_data/TD-TC-012232.step1.auth-only.json; step 2: test_data/TD-TC-012232.step2.completion.json; step 3: test_data/TD-TC-012232.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012233 |  | PASS | step 1: test_data/TD-TC-012233.step1.auth-only.json; step 2: test_data/TD-TC-012233.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012234 |  | PASS | step 1: test_data/TD-TC-012234.step1.auth-only.json; step 2: test_data/TD-TC-012234.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012235 |  | PASS | step 1: test_data/TD-TC-012235.step1.auth-only.json; step 2: test_data/TD-TC-012235.step2.completion.json; step 3: test_data/TD-TC-012235.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012236 |  | PASS | step 1: test_data/TD-TC-012236.step1.auth-only.json; step 2: test_data/TD-TC-012236.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012237 |  | PASS | step 1: test_data/TD-TC-012237.step1.auth-only.json; step 2: test_data/TD-TC-012237.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012238 |  | PASS | test_data/TD-TC-012238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012156 |  | PASS | test_data/TD-TC-012156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012157 |  | PASS | test_data/TD-TC-012157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012158 |  | PASS | step 1: test_data/TD-TC-012158.step1.auth-only.json; step 2: test_data/TD-TC-012158.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012159 |  | PASS | step 1: test_data/TD-TC-012159.step1.auth-only.json; step 2: test_data/TD-TC-012159.step2.completion.json; step 3: test_data/TD-TC-012159.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012160 |  | PASS | step 1: test_data/TD-TC-012160.step1.auth-only.json; step 2: test_data/TD-TC-012160.step2.completion.json; step 3: test_data/TD-TC-012160.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012161 |  | PASS | step 1: test_data/TD-TC-012161.step1.auth-only.json; step 2: test_data/TD-TC-012161.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012162 |  | PASS | step 1: test_data/TD-TC-012162.step1.auth-only.json; step 2: test_data/TD-TC-012162.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012163 |  | PASS | step 1: test_data/TD-TC-012163.step1.auth-only.json; step 2: test_data/TD-TC-012163.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012164 |  | PASS | step 1: test_data/TD-TC-012164.step1.auth-only.json; step 2: test_data/TD-TC-012164.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012165 |  | PASS | step 1: test_data/TD-TC-012165.step1.auth-only.json; step 2: test_data/TD-TC-012165.step2.completion.json; step 3: test_data/TD-TC-012165.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012166 |  | PASS | step 1: test_data/TD-TC-012166.step1.auth-only.json; step 2: test_data/TD-TC-012166.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012167 |  | PASS | test_data/TD-TC-012167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-012168 |  | PASS | step 1: test_data/TD-TC-012168.step1.auth-only.json; step 2: test_data/TD-TC-012168.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012170 |  | PASS | test_data/TD-TC-012170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012171 |  | PASS | test_data/TD-TC-012171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012172 |  | PASS | step 1: test_data/TD-TC-012172.step1.auth-only.json; step 2: test_data/TD-TC-012172.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012173 |  | PASS | step 1: test_data/TD-TC-012173.step1.auth-only.json; step 2: test_data/TD-TC-012173.step2.completion.json; step 3: test_data/TD-TC-012173.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012174 |  | PASS | step 1: test_data/TD-TC-012174.step1.auth-only.json; step 2: test_data/TD-TC-012174.step2.completion.json; step 3: test_data/TD-TC-012174.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012175 |  | PASS | step 1: test_data/TD-TC-012175.step1.auth-only.json; step 2: test_data/TD-TC-012175.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012176 |  | PASS | step 1: test_data/TD-TC-012176.step1.auth-only.json; step 2: test_data/TD-TC-012176.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012177 |  | PASS | step 1: test_data/TD-TC-012177.step1.auth-only.json; step 2: test_data/TD-TC-012177.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012178 |  | PASS | step 1: test_data/TD-TC-012178.step1.auth-only.json; step 2: test_data/TD-TC-012178.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012179 |  | PASS | step 1: test_data/TD-TC-012179.step1.auth-only.json; step 2: test_data/TD-TC-012179.step2.completion.json; step 3: test_data/TD-TC-012179.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012180 |  | PASS | step 1: test_data/TD-TC-012180.step1.auth-only.json; step 2: test_data/TD-TC-012180.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012181 |  | PASS | test_data/TD-TC-012181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-012182 |  | PASS | step 1: test_data/TD-TC-012182.step1.auth-only.json; step 2: test_data/TD-TC-012182.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012217 |  | PASS | test_data/TD-TC-012217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012218 |  | PASS | test_data/TD-TC-012218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012219 |  | PASS | step 1: test_data/TD-TC-012219.step1.auth-only.json; step 2: test_data/TD-TC-012219.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012220 |  | PASS | step 1: test_data/TD-TC-012220.step1.auth-only.json; step 2: test_data/TD-TC-012220.step2.completion.json; step 3: test_data/TD-TC-012220.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012221 |  | PASS | step 1: test_data/TD-TC-012221.step1.auth-only.json; step 2: test_data/TD-TC-012221.step2.completion.json; step 3: test_data/TD-TC-012221.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012222 |  | PASS | step 1: test_data/TD-TC-012222.step1.auth-only.json; step 2: test_data/TD-TC-012222.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012223 |  | PASS | step 1: test_data/TD-TC-012223.step1.auth-only.json; step 2: test_data/TD-TC-012223.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012224 |  | PASS | step 1: test_data/TD-TC-012224.step1.auth-only.json; step 2: test_data/TD-TC-012224.step2.completion.json; step 3: test_data/TD-TC-012224.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012225 |  | PASS | step 1: test_data/TD-TC-012225.step1.auth-only.json; step 2: test_data/TD-TC-012225.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012226 |  | PASS | step 1: test_data/TD-TC-012226.step1.auth-only.json; step 2: test_data/TD-TC-012226.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-012227 |  | PASS | test_data/TD-TC-012227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012184 |  | PASS | test_data/TD-TC-012184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012185 |  | PASS | test_data/TD-TC-012185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012186 |  | PASS | step 1: test_data/TD-TC-012186.step1.auth-only.json; step 2: test_data/TD-TC-012186.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012187 |  | PASS | step 1: test_data/TD-TC-012187.step1.auth-only.json; step 2: test_data/TD-TC-012187.step2.completion.json; step 3: test_data/TD-TC-012187.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012188 |  | PASS | step 1: test_data/TD-TC-012188.step1.auth-only.json; step 2: test_data/TD-TC-012188.step2.completion.json; step 3: test_data/TD-TC-012188.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012189 |  | PASS | step 1: test_data/TD-TC-012189.step1.auth-only.json; step 2: test_data/TD-TC-012189.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012190 |  | PASS | step 1: test_data/TD-TC-012190.step1.auth-only.json; step 2: test_data/TD-TC-012190.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012191 |  | PASS | step 1: test_data/TD-TC-012191.step1.auth-only.json; step 2: test_data/TD-TC-012191.step2.completion.json; step 3: test_data/TD-TC-012191.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012192 |  | PASS | step 1: test_data/TD-TC-012192.step1.auth-only.json; step 2: test_data/TD-TC-012192.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012193 |  | PASS | step 1: test_data/TD-TC-012193.step1.auth-only.json; step 2: test_data/TD-TC-012193.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012206 |  | PASS | test_data/TD-TC-012206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012207 |  | PASS | test_data/TD-TC-012207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012208 |  | PASS | step 1: test_data/TD-TC-012208.step1.auth-only.json; step 2: test_data/TD-TC-012208.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012209 |  | PASS | step 1: test_data/TD-TC-012209.step1.auth-only.json; step 2: test_data/TD-TC-012209.step2.completion.json; step 3: test_data/TD-TC-012209.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012210 |  | PASS | step 1: test_data/TD-TC-012210.step1.auth-only.json; step 2: test_data/TD-TC-012210.step2.completion.json; step 3: test_data/TD-TC-012210.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012211 |  | PASS | step 1: test_data/TD-TC-012211.step1.auth-only.json; step 2: test_data/TD-TC-012211.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012212 |  | PASS | step 1: test_data/TD-TC-012212.step1.auth-only.json; step 2: test_data/TD-TC-012212.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012213 |  | PASS | step 1: test_data/TD-TC-012213.step1.auth-only.json; step 2: test_data/TD-TC-012213.step2.completion.json; step 3: test_data/TD-TC-012213.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012214 |  | PASS | step 1: test_data/TD-TC-012214.step1.auth-only.json; step 2: test_data/TD-TC-012214.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012215 |  | PASS | step 1: test_data/TD-TC-012215.step1.auth-only.json; step 2: test_data/TD-TC-012215.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL | business_scenario | request | TC-012216 |  | PASS | test_data/TD-TC-012216.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012239 |  | PASS | test_data/TD-TC-012239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012240 |  | PASS | test_data/TD-TC-012240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012241 |  | PASS | step 1: test_data/TD-TC-012241.step1.moto-auth-only.json; step 2: test_data/TD-TC-012241.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012242 |  | PASS | step 1: test_data/TD-TC-012242.step1.moto-auth-only.json; step 2: test_data/TD-TC-012242.step2.completion.json; step 3: test_data/TD-TC-012242.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012243 |  | PASS | step 1: test_data/TD-TC-012243.step1.moto-auth-only.json; step 2: test_data/TD-TC-012243.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012244 |  | PASS | step 1: test_data/TD-TC-012244.step1.moto-auth-only.json; step 2: test_data/TD-TC-012244.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012245 |  | PASS | test_data/TD-TC-012245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012246 |  | PASS | test_data/TD-TC-012246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012247 |  | PASS | test_data/TD-TC-012247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012248 |  | PASS | test_data/TD-TC-012248.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012249 |  | PASS | test_data/TD-TC-012249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012250 |  | PASS | test_data/TD-TC-012250.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012251 |  | PASS | test_data/TD-TC-012251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-012252 |  | PASS | test_data/TD-TC-012252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012145 |  | PASS | test_data/TD-TC-012145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012146 |  | PASS | test_data/TD-TC-012146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012147 |  | PASS | step 1: test_data/TD-TC-012147.step1.moto-purchase.json; step 2: test_data/TD-TC-012147.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012148 |  | PASS | step 1: test_data/TD-TC-012148.step1.moto-purchase.json; step 2: test_data/TD-TC-012148.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012149 |  | PASS | step 1: test_data/TD-TC-012149.step1.moto-purchase.json; step 2: test_data/TD-TC-012149.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012150 |  | PASS | step 1: test_data/TD-TC-012150.step1.moto-purchase.json; step 2: test_data/TD-TC-012150.step2.timeout-reversal.json; step 3: test_data/TD-TC-012150.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012151 |  | PASS | step 1: test_data/TD-TC-012151.step1.moto-purchase.json; step 2: test_data/TD-TC-012151.step2.moto-reversal.json; step 3: test_data/TD-TC-012151.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012152 |  | PASS | step 1: test_data/TD-TC-012152.step1.moto-purchase.json; step 2: test_data/TD-TC-012152.step2.timeout-reversal.json; step 3: test_data/TD-TC-012152.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012153 |  | PASS | step 1: test_data/TD-TC-012153.step1.moto-purchase.json; step 2: test_data/TD-TC-012153.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012154 |  | PASS | test_data/TD-TC-012154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-012155 |  | PASS | test_data/TD-TC-012155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012019 |  | PASS | test_data/TD-TC-012019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012020 |  | PASS | test_data/TD-TC-012020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012022 |  | PASS | test_data/TD-TC-012022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012023 |  | PASS | test_data/TD-TC-012023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012024 |  | PASS | test_data/TD-TC-012024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012026 |  | PASS | test_data/TD-TC-012026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012027 |  | PASS | test_data/TD-TC-012027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012031 |  | PASS | test_data/TD-TC-012031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012032 |  | PASS | test_data/TD-TC-012032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012033 |  | PASS | test_data/TD-TC-012033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012034 |  | PASS | step 1: test_data/TD-TC-012034.step1.purchase.json; step 2: test_data/TD-TC-012034.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012035 |  | PASS | step 1: test_data/TD-TC-012035.step1.purchase.json; step 2: test_data/TD-TC-012035.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012036 |  | PASS | step 1: test_data/TD-TC-012036.step1.purchase.json; step 2: test_data/TD-TC-012036.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012037 |  | PASS | step 1: test_data/TD-TC-012037.step1.purchase.json; step 2: test_data/TD-TC-012037.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012038 |  | PASS | step 1: test_data/TD-TC-012038.step1.purchase.json; step 2: test_data/TD-TC-012038.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012039 |  | PASS | step 1: test_data/TD-TC-012039.step1.purchase.json; step 2: test_data/TD-TC-012039.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012040 |  | PASS | step 1: test_data/TD-TC-012040.step1.purchase.json; step 2: test_data/TD-TC-012040.step2.timeout-reversal.json; step 3: test_data/TD-TC-012040.step3.timeout-reversal.json; step 4: test_data/TD-TC-012040.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012041 |  | PASS | step 1: test_data/TD-TC-012041.step1.purchase.json; step 2: test_data/TD-TC-012041.step2.reversal.json; step 3: test_data/TD-TC-012041.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012042 |  | PASS | step 1: test_data/TD-TC-012042.step1.purchase.json; step 2: test_data/TD-TC-012042.step2.timeout-reversal.json; step 3: test_data/TD-TC-012042.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012043 |  | PASS | step 1: test_data/TD-TC-012043.step1.purchase.json; step 2: test_data/TD-TC-012043.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012046 |  | PASS | test_data/TD-TC-012046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012047 |  | PASS | test_data/TD-TC-012047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012049 |  | PASS | test_data/TD-TC-012049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012113 |  | PASS | test_data/TD-TC-012113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012114 |  | PASS | test_data/TD-TC-012114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012116 |  | PASS | test_data/TD-TC-012116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012117 |  | PASS | test_data/TD-TC-012117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012118 |  | PASS | test_data/TD-TC-012118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012120 |  | PASS | test_data/TD-TC-012120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012121 |  | PASS | test_data/TD-TC-012121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012125 |  | PASS | test_data/TD-TC-012125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012126 |  | PASS | test_data/TD-TC-012126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012127 |  | PASS | test_data/TD-TC-012127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012128 |  | PASS | test_data/TD-TC-012128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012129 |  | PASS | step 1: test_data/TD-TC-012129.step1.purchase.json; step 2: test_data/TD-TC-012129.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012130 |  | PASS | step 1: test_data/TD-TC-012130.step1.purchase.json; step 2: test_data/TD-TC-012130.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012131 |  | PASS | step 1: test_data/TD-TC-012131.step1.purchase.json; step 2: test_data/TD-TC-012131.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012132 |  | PASS | step 1: test_data/TD-TC-012132.step1.purchase.json; step 2: test_data/TD-TC-012132.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012133 |  | PASS | step 1: test_data/TD-TC-012133.step1.purchase.json; step 2: test_data/TD-TC-012133.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012134 |  | PASS | step 1: test_data/TD-TC-012134.step1.purchase.json; step 2: test_data/TD-TC-012134.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012135 |  | PASS | step 1: test_data/TD-TC-012135.step1.purchase.json; step 2: test_data/TD-TC-012135.step2.timeout-reversal.json; step 3: test_data/TD-TC-012135.step3.timeout-reversal.json; step 4: test_data/TD-TC-012135.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012136 |  | PASS | step 1: test_data/TD-TC-012136.step1.purchase.json; step 2: test_data/TD-TC-012136.step2.reversal.json; step 3: test_data/TD-TC-012136.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012137 |  | PASS | step 1: test_data/TD-TC-012137.step1.purchase.json; step 2: test_data/TD-TC-012137.step2.timeout-reversal.json; step 3: test_data/TD-TC-012137.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012138 |  | PASS | step 1: test_data/TD-TC-012138.step1.purchase.json; step 2: test_data/TD-TC-012138.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012141 |  | PASS | test_data/TD-TC-012141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012142 |  | PASS | test_data/TD-TC-012142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012144 |  | PASS | test_data/TD-TC-012144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011918 |  | PASS | test_data/TD-TC-011918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011919 |  | PASS | test_data/TD-TC-011919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011921 |  | PASS | test_data/TD-TC-011921.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011922 |  | PASS | test_data/TD-TC-011922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011923 |  | PASS | test_data/TD-TC-011923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011925 |  | PASS | test_data/TD-TC-011925.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011926 |  | PASS | test_data/TD-TC-011926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011930 |  | PASS | test_data/TD-TC-011930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011931 |  | PASS | test_data/TD-TC-011931.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011932 |  | PASS | test_data/TD-TC-011932.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011933 |  | PASS | test_data/TD-TC-011933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011935 |  | PASS | step 1: test_data/TD-TC-011935.step1.purchase.json; step 2: test_data/TD-TC-011935.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011936 |  | PASS | step 1: test_data/TD-TC-011936.step1.purchase.json; step 2: test_data/TD-TC-011936.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011937 |  | PASS | step 1: test_data/TD-TC-011937.step1.purchase.json; step 2: test_data/TD-TC-011937.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011938 |  | PASS | step 1: test_data/TD-TC-011938.step1.purchase.json; step 2: test_data/TD-TC-011938.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011939 |  | PASS | step 1: test_data/TD-TC-011939.step1.purchase.json; step 2: test_data/TD-TC-011939.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011940 |  | PASS | step 1: test_data/TD-TC-011940.step1.purchase.json; step 2: test_data/TD-TC-011940.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011941 |  | PASS | step 1: test_data/TD-TC-011941.step1.purchase.json; step 2: test_data/TD-TC-011941.step2.timeout-reversal.json; step 3: test_data/TD-TC-011941.step3.timeout-reversal.json; step 4: test_data/TD-TC-011941.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011942 |  | PASS | step 1: test_data/TD-TC-011942.step1.purchase.json; step 2: test_data/TD-TC-011942.step2.reversal.json; step 3: test_data/TD-TC-011942.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011943 |  | PASS | step 1: test_data/TD-TC-011943.step1.purchase.json; step 2: test_data/TD-TC-011943.step2.timeout-reversal.json; step 3: test_data/TD-TC-011943.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011944 |  | PASS | step 1: test_data/TD-TC-011944.step1.purchase.json; step 2: test_data/TD-TC-011944.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011948 |  | PASS | test_data/TD-TC-011948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011950 |  | PASS | test_data/TD-TC-011950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012323 |  | PASS | test_data/TD-TC-012323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-012325 |  | PASS | test_data/TD-TC-012325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011951 |  | PASS | test_data/TD-TC-011951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011952 |  | PASS | test_data/TD-TC-011952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011954 |  | PASS | test_data/TD-TC-011954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011955 |  | PASS | test_data/TD-TC-011955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011956 |  | PASS | test_data/TD-TC-011956.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011958 |  | PASS | test_data/TD-TC-011958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011959 |  | PASS | test_data/TD-TC-011959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011963 |  | PASS | test_data/TD-TC-011963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011964 |  | PASS | test_data/TD-TC-011964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011965 |  | PASS | test_data/TD-TC-011965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011967 |  | PASS | step 1: test_data/TD-TC-011967.step1.purchase.json; step 2: test_data/TD-TC-011967.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011968 |  | PASS | step 1: test_data/TD-TC-011968.step1.purchase.json; step 2: test_data/TD-TC-011968.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011969 |  | PASS | step 1: test_data/TD-TC-011969.step1.purchase.json; step 2: test_data/TD-TC-011969.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011970 |  | PASS | step 1: test_data/TD-TC-011970.step1.purchase.json; step 2: test_data/TD-TC-011970.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011971 |  | PASS | step 1: test_data/TD-TC-011971.step1.purchase.json; step 2: test_data/TD-TC-011971.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011972 |  | PASS | step 1: test_data/TD-TC-011972.step1.purchase.json; step 2: test_data/TD-TC-011972.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011973 |  | PASS | step 1: test_data/TD-TC-011973.step1.purchase.json; step 2: test_data/TD-TC-011973.step2.timeout-reversal.json; step 3: test_data/TD-TC-011973.step3.timeout-reversal.json; step 4: test_data/TD-TC-011973.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011974 |  | PASS | step 1: test_data/TD-TC-011974.step1.purchase.json; step 2: test_data/TD-TC-011974.step2.reversal.json; step 3: test_data/TD-TC-011974.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011975 |  | PASS | step 1: test_data/TD-TC-011975.step1.purchase.json; step 2: test_data/TD-TC-011975.step2.timeout-reversal.json; step 3: test_data/TD-TC-011975.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011976 |  | PASS | step 1: test_data/TD-TC-011976.step1.purchase.json; step 2: test_data/TD-TC-011976.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011980 |  | PASS | test_data/TD-TC-011980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011982 |  | PASS | test_data/TD-TC-011982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012322 |  | PASS | test_data/TD-TC-012322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012082 |  | PASS | test_data/TD-TC-012082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012083 |  | PASS | test_data/TD-TC-012083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012085 |  | PASS | test_data/TD-TC-012085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012086 |  | PASS | test_data/TD-TC-012086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012087 |  | PASS | test_data/TD-TC-012087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012089 |  | PASS | test_data/TD-TC-012089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012090 |  | PASS | test_data/TD-TC-012090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012094 |  | PASS | test_data/TD-TC-012094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012095 |  | PASS | test_data/TD-TC-012095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012096 |  | PASS | test_data/TD-TC-012096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012097 |  | PASS | step 1: test_data/TD-TC-012097.step1.purchase.json; step 2: test_data/TD-TC-012097.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012098 |  | PASS | step 1: test_data/TD-TC-012098.step1.purchase.json; step 2: test_data/TD-TC-012098.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012099 |  | PASS | step 1: test_data/TD-TC-012099.step1.purchase.json; step 2: test_data/TD-TC-012099.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012100 |  | PASS | step 1: test_data/TD-TC-012100.step1.purchase.json; step 2: test_data/TD-TC-012100.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012101 |  | PASS | step 1: test_data/TD-TC-012101.step1.purchase.json; step 2: test_data/TD-TC-012101.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012102 |  | PASS | step 1: test_data/TD-TC-012102.step1.purchase.json; step 2: test_data/TD-TC-012102.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012103 |  | PASS | step 1: test_data/TD-TC-012103.step1.purchase.json; step 2: test_data/TD-TC-012103.step2.timeout-reversal.json; step 3: test_data/TD-TC-012103.step3.timeout-reversal.json; step 4: test_data/TD-TC-012103.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012104 |  | PASS | step 1: test_data/TD-TC-012104.step1.purchase.json; step 2: test_data/TD-TC-012104.step2.reversal.json; step 3: test_data/TD-TC-012104.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012105 |  | PASS | step 1: test_data/TD-TC-012105.step1.purchase.json; step 2: test_data/TD-TC-012105.step2.timeout-reversal.json; step 3: test_data/TD-TC-012105.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012106 |  | PASS | step 1: test_data/TD-TC-012106.step1.purchase.json; step 2: test_data/TD-TC-012106.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012109 |  | PASS | test_data/TD-TC-012109.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012110 |  | PASS | test_data/TD-TC-012110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012112 |  | PASS | test_data/TD-TC-012112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011983 |  | PASS | test_data/TD-TC-011983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011984 |  | PASS | test_data/TD-TC-011984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011986 |  | PASS | test_data/TD-TC-011986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011987 |  | PASS | test_data/TD-TC-011987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011988 |  | PASS | test_data/TD-TC-011988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011990 |  | PASS | test_data/TD-TC-011990.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011991 |  | PASS | test_data/TD-TC-011991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011995 |  | PASS | test_data/TD-TC-011995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011996 |  | PASS | test_data/TD-TC-011996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011997 |  | PASS | test_data/TD-TC-011997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011998 |  | PASS | test_data/TD-TC-011998.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011999 |  | PASS | test_data/TD-TC-011999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012000 |  | PASS | test_data/TD-TC-012000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012001 |  | PASS | step 1: test_data/TD-TC-012001.step1.purchase.json; step 2: test_data/TD-TC-012001.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012002 |  | PASS | step 1: test_data/TD-TC-012002.step1.purchase.json; step 2: test_data/TD-TC-012002.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012003 |  | PASS | step 1: test_data/TD-TC-012003.step1.purchase.json; step 2: test_data/TD-TC-012003.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012004 |  | PASS | step 1: test_data/TD-TC-012004.step1.purchase.json; step 2: test_data/TD-TC-012004.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012005 |  | PASS | step 1: test_data/TD-TC-012005.step1.purchase.json; step 2: test_data/TD-TC-012005.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012006 |  | PASS | step 1: test_data/TD-TC-012006.step1.purchase.json; step 2: test_data/TD-TC-012006.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012007 |  | PASS | step 1: test_data/TD-TC-012007.step1.purchase.json; step 2: test_data/TD-TC-012007.step2.timeout-reversal.json; step 3: test_data/TD-TC-012007.step3.timeout-reversal.json; step 4: test_data/TD-TC-012007.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012008 |  | PASS | step 1: test_data/TD-TC-012008.step1.purchase.json; step 2: test_data/TD-TC-012008.step2.reversal.json; step 3: test_data/TD-TC-012008.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012009 |  | PASS | step 1: test_data/TD-TC-012009.step1.purchase.json; step 2: test_data/TD-TC-012009.step2.timeout-reversal.json; step 3: test_data/TD-TC-012009.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012010 |  | PASS | step 1: test_data/TD-TC-012010.step1.purchase.json; step 2: test_data/TD-TC-012010.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012014 |  | PASS | test_data/TD-TC-012014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012016 |  | PASS | test_data/TD-TC-012016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012017 |  | PASS | test_data/TD-TC-012017.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012018 |  | PASS | test_data/TD-TC-012018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012050 |  | PASS | test_data/TD-TC-012050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012051 |  | PASS | test_data/TD-TC-012051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012053 |  | PASS | test_data/TD-TC-012053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012054 |  | PASS | test_data/TD-TC-012054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012055 |  | PASS | test_data/TD-TC-012055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012057 |  | PASS | test_data/TD-TC-012057.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012058 |  | PASS | test_data/TD-TC-012058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012062 |  | PASS | test_data/TD-TC-012062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012063 |  | PASS | test_data/TD-TC-012063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012064 |  | PASS | test_data/TD-TC-012064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012065 |  | PASS | test_data/TD-TC-012065.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012066 |  | PASS | step 1: test_data/TD-TC-012066.step1.purchase.json; step 2: test_data/TD-TC-012066.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012067 |  | PASS | step 1: test_data/TD-TC-012067.step1.purchase.json; step 2: test_data/TD-TC-012067.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012068 |  | PASS | step 1: test_data/TD-TC-012068.step1.purchase.json; step 2: test_data/TD-TC-012068.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012069 |  | PASS | step 1: test_data/TD-TC-012069.step1.purchase.json; step 2: test_data/TD-TC-012069.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012070 |  | PASS | step 1: test_data/TD-TC-012070.step1.purchase.json; step 2: test_data/TD-TC-012070.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012071 |  | PASS | step 1: test_data/TD-TC-012071.step1.purchase.json; step 2: test_data/TD-TC-012071.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012072 |  | PASS | step 1: test_data/TD-TC-012072.step1.purchase.json; step 2: test_data/TD-TC-012072.step2.timeout-reversal.json; step 3: test_data/TD-TC-012072.step3.timeout-reversal.json; step 4: test_data/TD-TC-012072.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012073 |  | PASS | step 1: test_data/TD-TC-012073.step1.purchase.json; step 2: test_data/TD-TC-012073.step2.reversal.json; step 3: test_data/TD-TC-012073.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012074 |  | PASS | step 1: test_data/TD-TC-012074.step1.purchase.json; step 2: test_data/TD-TC-012074.step2.timeout-reversal.json; step 3: test_data/TD-TC-012074.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012075 |  | PASS | step 1: test_data/TD-TC-012075.step1.purchase.json; step 2: test_data/TD-TC-012075.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012078 |  | PASS | test_data/TD-TC-012078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012079 |  | PASS | test_data/TD-TC-012079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL | business_scenario | request | TC-012081 |  | PASS | test_data/TD-TC-012081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012273 |  | PASS | test_data/TD-TC-012273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012274 |  | PASS | test_data/TD-TC-012274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012275 |  | PASS | step 1: test_data/TD-TC-012275.step1.return.json; step 2: test_data/TD-TC-012275.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012276 |  | PASS | step 1: test_data/TD-TC-012276.step1.return.json; step 2: test_data/TD-TC-012276.step2.void-return.json; step 3: test_data/TD-TC-012276.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012277 |  | PASS | step 1: test_data/TD-TC-012277.step1.return.json; step 2: test_data/TD-TC-012277.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012278 |  | PASS | test_data/TD-TC-012278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012291 |  | PASS | test_data/TD-TC-012291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012292 |  | PASS | test_data/TD-TC-012292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012293 |  | PASS | step 1: test_data/TD-TC-012293.step1.return.json; step 2: test_data/TD-TC-012293.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012294 |  | PASS | step 1: test_data/TD-TC-012294.step1.return.json; step 2: test_data/TD-TC-012294.step2.void-return.json; step 3: test_data/TD-TC-012294.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012295 |  | PASS | step 1: test_data/TD-TC-012295.step1.return.json; step 2: test_data/TD-TC-012295.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012296 |  | PASS | test_data/TD-TC-012296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012253 |  | PASS | test_data/TD-TC-012253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012254 |  | PASS | test_data/TD-TC-012254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012255 |  | PASS | step 1: test_data/TD-TC-012255.step1.return.json; step 2: test_data/TD-TC-012255.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012256 |  | PASS | step 1: test_data/TD-TC-012256.step1.return.json; step 2: test_data/TD-TC-012256.step2.void-return.json; step 3: test_data/TD-TC-012256.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012257 |  | PASS | step 1: test_data/TD-TC-012257.step1.return.json; step 2: test_data/TD-TC-012257.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012258 |  | PASS | test_data/TD-TC-012258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012320 |  | PASS | test_data/TD-TC-012320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012321 |  | PASS | test_data/TD-TC-012321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT | business_scenario | request | TC-012324 |  | PASS | test_data/TD-TC-012324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-012260 |  | PASS | test_data/TD-TC-012260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-012261 |  | PASS | test_data/TD-TC-012261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-012262 |  | PASS | step 1: test_data/TD-TC-012262.step1.return.json; step 2: test_data/TD-TC-012262.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-012263 |  | PASS | step 1: test_data/TD-TC-012263.step1.return.json; step 2: test_data/TD-TC-012263.step2.void-return.json; step 3: test_data/TD-TC-012263.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-012264 |  | PASS | step 1: test_data/TD-TC-012264.step1.return.json; step 2: test_data/TD-TC-012264.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-012265 |  | PASS | test_data/TD-TC-012265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-012285 |  | PASS | test_data/TD-TC-012285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-012286 |  | PASS | test_data/TD-TC-012286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-012287 |  | PASS | step 1: test_data/TD-TC-012287.step1.return.json; step 2: test_data/TD-TC-012287.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-012288 |  | PASS | step 1: test_data/TD-TC-012288.step1.return.json; step 2: test_data/TD-TC-012288.step2.void-return.json; step 3: test_data/TD-TC-012288.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-012289 |  | PASS | step 1: test_data/TD-TC-012289.step1.return.json; step 2: test_data/TD-TC-012289.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK | business_scenario | request | TC-012290 |  | PASS | test_data/TD-TC-012290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-012267 |  | PASS | test_data/TD-TC-012267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-012268 |  | PASS | test_data/TD-TC-012268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-012269 |  | PASS | step 1: test_data/TD-TC-012269.step1.return.json; step 2: test_data/TD-TC-012269.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-012270 |  | PASS | step 1: test_data/TD-TC-012270.step1.return.json; step 2: test_data/TD-TC-012270.step2.void-return.json; step 3: test_data/TD-TC-012270.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-012271 |  | PASS | step 1: test_data/TD-TC-012271.step1.return.json; step 2: test_data/TD-TC-012271.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL | business_scenario | request | TC-012279 |  | PASS | test_data/TD-TC-012279.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL | business_scenario | request | TC-012280 |  | PASS | test_data/TD-TC-012280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL | business_scenario | request | TC-012281 |  | PASS | step 1: test_data/TD-TC-012281.step1.return.json; step 2: test_data/TD-TC-012281.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL | business_scenario | request | TC-012282 |  | PASS | step 1: test_data/TD-TC-012282.step1.return.json; step 2: test_data/TD-TC-012282.step2.void-return.json; step 3: test_data/TD-TC-012282.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL | business_scenario | request | TC-012283 |  | PASS | step 1: test_data/TD-TC-012283.step1.return.json; step 2: test_data/TD-TC-012283.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL | business_scenario | request | TC-012284 |  | PASS | test_data/TD-TC-012284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-026D6CFE | BUYPASS ATL105 HSBC Direct Proprietary | TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-026D6CFE — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 HSBC Direct Proprietary
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012303** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe — TC-012303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012303.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012304** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe — TC-012304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012304.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012305** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe — TC-012305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012305.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-012305.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012305.step2.totals.json`
  - **TC-012306** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe — TC-012306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012306.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012315** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device — TC-012315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012315.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012316** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device — TC-012316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012316.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012317** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device — TC-012317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012317.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-012317.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012317.step2.totals.json`
  - **TC-012318** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device — TC-012318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012318.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012311** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback — TC-012311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012311.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012312** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback — TC-012312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012312.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012313** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback — TC-012313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012313.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-012313.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012313.step2.totals.json`
  - **TC-012314** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback — TC-012314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012314.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012297** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe — TC-012297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012297.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012298** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe — TC-012298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012298.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012299** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe — TC-012299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012299.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-012299.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012299.step2.totals.json`
  - **TC-012300** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe — TC-012300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012300.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012301** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe — TC-012301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012301.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012302** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe — TC-012302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012302.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012307** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed — TC-012307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012307.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012308** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed — TC-012308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012308.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012309** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed — TC-012309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012309.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-012309.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012309.step2.totals.json`
  - **TC-012310** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed — TC-012310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012310.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012195** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012195.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012196** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012196.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012197** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012197.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012197.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012197.step2.completion.json`
  - **TC-012198** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012198.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012198.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012198.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012198.step3.reversal.json`
  - **TC-012199** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012199.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012199.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012199.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012199.step3.timeout-reversal.json`
  - **TC-012200** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012200.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012200.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012200.step2.completion.json`
  - **TC-012201** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012201.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012201.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012201.step2.completion.json`
  - **TC-012202** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012202.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012202.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012202.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012202.step3.totals.json`
  - **TC-012203** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012203.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012203.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012203.step2.totals.json`
  - **TC-012204** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012204.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012204.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012204.step2.completion.json`
  - **TC-012205** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe — TC-012205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012205.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012228** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012228.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012229** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012229.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012230** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012230.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012230.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012230.step2.completion.json`
  - **TC-012231** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012231.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012231.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012231.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012231.step3.reversal.json`
  - **TC-012232** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012232.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012232.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012232.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012232.step3.timeout-reversal.json`
  - **TC-012233** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012233.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012233.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012233.step2.completion.json`
  - **TC-012234** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012234.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012234.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012234.step2.completion.json`
  - **TC-012235** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012235.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012235.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012235.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012235.step3.totals.json`
  - **TC-012236** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012236.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012236.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012236.step2.totals.json`
  - **TC-012237** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012237.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012237.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012237.step2.completion.json`
  - **TC-012238** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-012238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012238.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012156** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012156.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012157** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012157.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012158** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012158.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012158.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012158.step2.completion.json`
  - **TC-012159** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012159.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012159.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012159.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012159.step3.reversal.json`
  - **TC-012160** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012160.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012160.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012160.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012160.step3.timeout-reversal.json`
  - **TC-012161** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012161.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012161.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012161.step2.completion.json`
  - **TC-012162** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012162.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012162.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012162.step2.completion.json`
  - **TC-012163** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012163.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012163.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012163.step2.completion.json`
  - **TC-012164** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012164.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012164.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012164.step2.completion.json`
  - **TC-012165** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012165.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012165.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012165.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012165.step3.totals.json`
  - **TC-012166** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012166.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012166.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012166.step2.totals.json`
  - **TC-012167** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012167.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012168** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip — TC-012168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012168.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012168.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012168.step2.completion.json`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012170** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012170.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012171** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012171.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012172** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012172.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012172.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012172.step2.completion.json`
  - **TC-012173** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012173.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012173.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012173.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012173.step3.reversal.json`
  - **TC-012174** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012174.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012174.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012174.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012174.step3.timeout-reversal.json`
  - **TC-012175** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012175.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012175.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012175.step2.completion.json`
  - **TC-012176** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012176.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012176.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012176.step2.completion.json`
  - **TC-012177** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012177.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012177.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012177.step2.completion.json`
  - **TC-012178** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012178.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012178.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012178.step2.completion.json`
  - **TC-012179** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012179.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012179.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012179.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012179.step3.totals.json`
  - **TC-012180** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012180.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012180.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012180.step2.totals.json`
  - **TC-012181** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012181.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012182** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip — TC-012182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012182.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012182.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012182.step2.completion.json`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012217** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012217.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012218** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012218.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012219** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012219.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012219.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012219.step2.completion.json`
  - **TC-012220** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012220.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012220.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012220.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012220.step3.reversal.json`
  - **TC-012221** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012221.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012221.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012221.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012221.step3.timeout-reversal.json`
  - **TC-012222** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012222.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012222.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012222.step2.completion.json`
  - **TC-012223** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012223.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012223.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012223.step2.completion.json`
  - **TC-012224** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012224.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012224.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012224.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012224.step3.totals.json`
  - **TC-012225** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012225.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012225.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012225.step2.totals.json`
  - **TC-012226** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012226.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012226.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012226.step2.completion.json`
  - **TC-012227** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback — TC-012227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012227.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012184** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012184.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012185** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012185.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012186** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012186.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012186.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012186.step2.completion.json`
  - **TC-012187** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012187.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012187.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012187.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012187.step3.reversal.json`
  - **TC-012188** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012188.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012188.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012188.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012188.step3.timeout-reversal.json`
  - **TC-012189** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012189.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012189.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012189.step2.completion.json`
  - **TC-012190** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012190.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012190.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012190.step2.completion.json`
  - **TC-012191** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012191.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012191.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012191.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012191.step3.totals.json`
  - **TC-012192** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012192.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012192.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012192.step2.totals.json`
  - **TC-012193** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe — TC-012193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012193.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012193.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012193.step2.completion.json`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012206** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012206.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012207** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012207.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012208** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012208.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012208.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012208.step2.completion.json`
  - **TC-012209** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012209.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012209.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012209.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012209.step3.reversal.json`
  - **TC-012210** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012210.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012210.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012210.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012210.step3.timeout-reversal.json`
  - **TC-012211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012211.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012211.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012211.step2.completion.json`
  - **TC-012212** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012212.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012212.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012212.step2.completion.json`
  - **TC-012213** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012213.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012213.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012213.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012213.step3.totals.json`
  - **TC-012214** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012214.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012214.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012214.step2.totals.json`
  - **TC-012215** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012215.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012215.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012215.step2.completion.json`
  - **TC-012216** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed — TC-012216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012216.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012239** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012239.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012240** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012240.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012241** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012241.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-012241.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-012241.step2.completion.json`
  - **TC-012242** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012242.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-012242.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-012242.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012242.step3.totals.json`
  - **TC-012243** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012243.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-012243.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012243.step2.totals.json`
  - **TC-012244** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012244.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-012244.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-012244.step2.completion.json`
  - **TC-012245** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012245.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012246** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012246.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012247** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012247.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012248** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012248.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012249** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012249.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012250** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012250.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012251** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012251.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012252** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-012252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012252.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012145** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012145.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012146** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012146.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012147** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012147.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012147.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-012147.step2.moto-reversal.json`
  - **TC-012148** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012148.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012148.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012148.step2.timeout-reversal.json`
  - **TC-012149** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012149.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012149.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012149.step2.timeout-reversal.json`
  - **TC-012150** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012150.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012150.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012150.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012150.step3.moto-purchase.json`
  - **TC-012151** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012151.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012151.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-012151.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012151.step3.totals.json`
  - **TC-012152** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012152.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012152.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012152.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012152.step3.totals.json`
  - **TC-012153** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012153.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-012153.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012153.step2.totals.json`
  - **TC-012154** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012154.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012155** — BUYPASS ATL105 HSBC Direct Proprietary Mail/Phone Purchase – Manual / Keyed — TC-012155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012155.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012019** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012019.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012020** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012020.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012022** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012022.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012023** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012023.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012024** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012024.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012026** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012026.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012027** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012027.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012031** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012031.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012032** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012032.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012033** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012033.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012034** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012034.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012034.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012034.step2.reversal.json`
  - **TC-012035** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012035.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012035.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012035.step2.timeout-reversal.json`
  - **TC-012036** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012036.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012036.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012036.step2.void.json`
  - **TC-012037** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012037.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012037.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012037.step2.timeout-reversal.json`
  - **TC-012038** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012038.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012038.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012038.step2.split-tender.json`
  - **TC-012039** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012039.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012039.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012039.step2.timeout-reversal.json`
  - **TC-012040** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012040.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012040.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012040.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012040.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012040.step4.timeout-reversal.json`
  - **TC-012041** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012041.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012041.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012041.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012041.step3.totals.json`
  - **TC-012042** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012042.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012042.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012042.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012042.step3.totals.json`
  - **TC-012043** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012043.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012043.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012043.step2.totals.json`
  - **TC-012046** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012046.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012047** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012047.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012049** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012049.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012113** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012113.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012114** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012114.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012116** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012116.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012117** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012117.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012118** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012118.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012120** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012120.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012121** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012121.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012125** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012125.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012126** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012126.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012127** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012127.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012128** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012128.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012129** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012129.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012129.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012129.step2.reversal.json`
  - **TC-012130** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012130.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012130.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012130.step2.timeout-reversal.json`
  - **TC-012131** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012131.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012131.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012131.step2.void.json`
  - **TC-012132** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012132.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012132.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012132.step2.timeout-reversal.json`
  - **TC-012133** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012133.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012133.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012133.step2.split-tender.json`
  - **TC-012134** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012134.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012134.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012134.step2.timeout-reversal.json`
  - **TC-012135** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012135.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012135.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012135.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012135.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012135.step4.timeout-reversal.json`
  - **TC-012136** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012136.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012136.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012136.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012136.step3.totals.json`
  - **TC-012137** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012137.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012137.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012137.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012137.step3.totals.json`
  - **TC-012138** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012138.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012138.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012138.step2.totals.json`
  - **TC-012141** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012141.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012142** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012142.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012144** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012144.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011918** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011918.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011919** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011919.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011921** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011921.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011922** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011922.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011923** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011923.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011925** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011925.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011926** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011926.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011930** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011930.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011931** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011931.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011932** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011932.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011933** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011933.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011935** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011935.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011935.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011935.step2.reversal.json`
  - **TC-011936** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011936.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011936.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011936.step2.timeout-reversal.json`
  - **TC-011937** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011937.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011937.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011937.step2.void.json`
  - **TC-011938** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011938.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011938.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011938.step2.timeout-reversal.json`
  - **TC-011939** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011939.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011939.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011939.step2.split-tender.json`
  - **TC-011940** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011940.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011940.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011940.step2.timeout-reversal.json`
  - **TC-011941** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011941.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011941.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011941.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011941.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011941.step4.timeout-reversal.json`
  - **TC-011942** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011942.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011942.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011942.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011942.step3.totals.json`
  - **TC-011943** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011943.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011943.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011943.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011943.step3.totals.json`
  - **TC-011944** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011944.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011944.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011944.step2.totals.json`
  - **TC-011948** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011948.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011950** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-011950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011950.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012323** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-012323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012323.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012325** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip — TC-012325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012325.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011951** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011951.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011952** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011952.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011954** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011954.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011955** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011955.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011956** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011956.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011958** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011958.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011959** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011959.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011963** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011963.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011964** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011964.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011965** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011965.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011967** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011967.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011967.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011967.step2.reversal.json`
  - **TC-011968** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011968.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011968.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011968.step2.timeout-reversal.json`
  - **TC-011969** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011969.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011969.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011969.step2.void.json`
  - **TC-011970** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011970.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011970.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011970.step2.timeout-reversal.json`
  - **TC-011971** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011971.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011971.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011971.step2.split-tender.json`
  - **TC-011972** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011972.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011972.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011972.step2.timeout-reversal.json`
  - **TC-011973** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011973.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011973.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011973.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011973.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011973.step4.timeout-reversal.json`
  - **TC-011974** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011974.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011974.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011974.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011974.step3.totals.json`
  - **TC-011975** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011975.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011975.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011975.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011975.step3.totals.json`
  - **TC-011976** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011976.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011976.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011976.step2.totals.json`
  - **TC-011980** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011980.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011982** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-011982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011982.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012322** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip — TC-012322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012322.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012082** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012083** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012083.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012085** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012085.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012086** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012086.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012087** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012087.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012089** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012089.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012090** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012090.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012094** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012094.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012095** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012095.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012096** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012096.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012097** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012097.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012097.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012097.step2.reversal.json`
  - **TC-012098** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012098.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012098.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012098.step2.timeout-reversal.json`
  - **TC-012099** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012099.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012099.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012099.step2.void.json`
  - **TC-012100** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012100.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012100.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012100.step2.timeout-reversal.json`
  - **TC-012101** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012101.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012101.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012101.step2.split-tender.json`
  - **TC-012102** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012102.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012102.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012102.step2.timeout-reversal.json`
  - **TC-012103** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012103.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012103.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012103.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012103.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012103.step4.timeout-reversal.json`
  - **TC-012104** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012104.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012104.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012104.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012104.step3.totals.json`
  - **TC-012105** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012105.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012105.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012105.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012105.step3.totals.json`
  - **TC-012106** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012106.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012106.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012106.step2.totals.json`
  - **TC-012109** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012109.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012110** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012110.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012112** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback — TC-012112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012112.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011983** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011983.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011984** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011984.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011986** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011986.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011987** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011987.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011988** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011988.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011990** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011990.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011991** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011991.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011995** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011995.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011996** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011996.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011997** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011997.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011998** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011998.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011999** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-011999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011999.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012000** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012000.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012001** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012001.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012001.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012001.step2.reversal.json`
  - **TC-012002** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012002.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012002.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012002.step2.timeout-reversal.json`
  - **TC-012003** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012003.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012003.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012003.step2.void.json`
  - **TC-012004** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012004.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012004.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012004.step2.timeout-reversal.json`
  - **TC-012005** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012005.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012005.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012005.step2.split-tender.json`
  - **TC-012006** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012006.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012006.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012006.step2.timeout-reversal.json`
  - **TC-012007** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012007.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012007.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012007.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012007.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012007.step4.timeout-reversal.json`
  - **TC-012008** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012008.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012008.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012008.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012008.step3.totals.json`
  - **TC-012009** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012009.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012009.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012009.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012009.step3.totals.json`
  - **TC-012010** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012010.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012010.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012010.step2.totals.json`
  - **TC-012014** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012014.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012016** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012016.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012017** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012017.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012018** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe — TC-012018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012018.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012050** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012050.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012051.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012053** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012053.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012054** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012054.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012055** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012055.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012057** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012057.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012058** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012058.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012062** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012062.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012063** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012063.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012064** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012064.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012065** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012065.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012066** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012066.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012066.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012066.step2.reversal.json`
  - **TC-012067** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012067.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012067.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012067.step2.timeout-reversal.json`
  - **TC-012068** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012068.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012068.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012068.step2.void.json`
  - **TC-012069** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012069.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012069.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012069.step2.timeout-reversal.json`
  - **TC-012070** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012070.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012070.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012070.step2.split-tender.json`
  - **TC-012071** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012071.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012071.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012071.step2.timeout-reversal.json`
  - **TC-012072** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012072.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012072.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012072.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012072.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012072.step4.timeout-reversal.json`
  - **TC-012073** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012073.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012073.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012073.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012073.step3.totals.json`
  - **TC-012074** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012074.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012074.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012074.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012074.step3.totals.json`
  - **TC-012075** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012075.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012075.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012075.step2.totals.json`
  - **TC-012078** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012078.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012079** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012079.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012081** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed — TC-012081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012081.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012273** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-012273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012273.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012274** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-012274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012274.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012275** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-012275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012275.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012275.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012275.step2.void-return.json`
  - **TC-012276** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-012276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012276.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012276.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012276.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012276.step3.totals.json`
  - **TC-012277** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-012277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012277.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012277.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012277.step2.totals.json`
  - **TC-012278** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-012278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012278.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012291** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-012291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012291.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012292** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-012292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012292.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012293** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-012293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012293.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012293.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012293.step2.void-return.json`
  - **TC-012294** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-012294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012294.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012294.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012294.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012294.step3.totals.json`
  - **TC-012295** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-012295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012295.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012295.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012295.step2.totals.json`
  - **TC-012296** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-012296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012296.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012253** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012253.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012254** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012254.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012255** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012255.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012255.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012255.step2.void-return.json`
  - **TC-012256** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012256.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012256.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012256.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012256.step3.totals.json`
  - **TC-012257** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012257.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012257.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012257.step2.totals.json`
  - **TC-012258** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012258.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012320** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012320.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-012321** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012321.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-012324** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip — TC-012324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012324.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012260** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip — TC-012260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012260.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012261** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip — TC-012261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012261.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012262** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip — TC-012262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012262.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012262.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012262.step2.void-return.json`
  - **TC-012263** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip — TC-012263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012263.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012263.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012263.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012263.step3.totals.json`
  - **TC-012264** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip — TC-012264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012264.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012264.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012264.step2.totals.json`
  - **TC-012265** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip — TC-012265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012265.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012285** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback — TC-012285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012285.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012286** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback — TC-012286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012286.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012287** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback — TC-012287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012287.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012287.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012287.step2.void-return.json`
  - **TC-012288** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback — TC-012288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012288.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012288.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012288.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012288.step3.totals.json`
  - **TC-012289** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback — TC-012289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012289.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012289.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012289.step2.totals.json`
  - **TC-012290** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback — TC-012290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012290.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012267** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe — TC-012267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012267.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012268** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe — TC-012268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012268.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012269** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe — TC-012269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012269.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012269.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012269.step2.void-return.json`
  - **TC-012270** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe — TC-012270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012270.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012270.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012270.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012270.step3.totals.json`
  - **TC-012271** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe — TC-012271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012271.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012271.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012271.step2.totals.json`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012279** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed — TC-012279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012279.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012280** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed — TC-012280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012280.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012281** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed — TC-012281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012281.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012281.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012281.step2.void-return.json`
  - **TC-012282** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed — TC-012282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012282.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012282.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012282.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012282.step3.totals.json`
  - **TC-012283** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed — TC-012283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012283.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012283.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012283.step2.totals.json`
  - **TC-012284** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed — TC-012284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012284.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-HSBC_DIRECT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 HSBC Direct Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
