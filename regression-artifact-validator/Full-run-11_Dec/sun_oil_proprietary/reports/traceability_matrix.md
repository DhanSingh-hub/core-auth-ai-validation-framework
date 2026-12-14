# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-20fa3eb703` · Filter `full-atl105` · Selection `{"network": ["SUN_OIL"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:59:32.245701+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:59:33.844395+00:00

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
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011339 |  | PASS | test_data/TD-TC-011339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011340 |  | PASS | test_data/TD-TC-011340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011341 |  | PASS | step 1: test_data/TD-TC-011341.step1.account-verification.json; step 2: test_data/TD-TC-011341.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011342 |  | PASS | test_data/TD-TC-011342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011351 |  | PASS | test_data/TD-TC-011351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011352 |  | PASS | test_data/TD-TC-011352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011353 |  | PASS | step 1: test_data/TD-TC-011353.step1.account-verification.json; step 2: test_data/TD-TC-011353.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-011354 |  | PASS | test_data/TD-TC-011354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011347 |  | PASS | test_data/TD-TC-011347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011348 |  | PASS | test_data/TD-TC-011348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011349 |  | PASS | step 1: test_data/TD-TC-011349.step1.account-verification.json; step 2: test_data/TD-TC-011349.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-011350 |  | PASS | test_data/TD-TC-011350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011333 |  | PASS | test_data/TD-TC-011333.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011334 |  | PASS | test_data/TD-TC-011334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011335 |  | PASS | step 1: test_data/TD-TC-011335.step1.account-verification.json; step 2: test_data/TD-TC-011335.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011336 |  | PASS | test_data/TD-TC-011336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011337 |  | PASS | test_data/TD-TC-011337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-011338 |  | PASS | test_data/TD-TC-011338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011343 |  | PASS | test_data/TD-TC-011343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011344 |  | PASS | test_data/TD-TC-011344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011345 |  | PASS | step 1: test_data/TD-TC-011345.step1.account-verification.json; step 2: test_data/TD-TC-011345.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-011346 |  | PASS | test_data/TD-TC-011346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011231 |  | PASS | test_data/TD-TC-011231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011232 |  | PASS | test_data/TD-TC-011232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011233 |  | PASS | step 1: test_data/TD-TC-011233.step1.auth-only.json; step 2: test_data/TD-TC-011233.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011234 |  | PASS | step 1: test_data/TD-TC-011234.step1.auth-only.json; step 2: test_data/TD-TC-011234.step2.completion.json; step 3: test_data/TD-TC-011234.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011235 |  | PASS | step 1: test_data/TD-TC-011235.step1.auth-only.json; step 2: test_data/TD-TC-011235.step2.completion.json; step 3: test_data/TD-TC-011235.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011236 |  | PASS | step 1: test_data/TD-TC-011236.step1.auth-only.json; step 2: test_data/TD-TC-011236.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011237 |  | PASS | step 1: test_data/TD-TC-011237.step1.auth-only.json; step 2: test_data/TD-TC-011237.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011238 |  | PASS | step 1: test_data/TD-TC-011238.step1.auth-only.json; step 2: test_data/TD-TC-011238.step2.completion.json; step 3: test_data/TD-TC-011238.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011239 |  | PASS | step 1: test_data/TD-TC-011239.step1.auth-only.json; step 2: test_data/TD-TC-011239.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011240 |  | PASS | step 1: test_data/TD-TC-011240.step1.auth-only.json; step 2: test_data/TD-TC-011240.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011241 |  | PASS | test_data/TD-TC-011241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011264 |  | PASS | test_data/TD-TC-011264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011265 |  | PASS | test_data/TD-TC-011265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011266 |  | PASS | step 1: test_data/TD-TC-011266.step1.auth-only.json; step 2: test_data/TD-TC-011266.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011267 |  | PASS | step 1: test_data/TD-TC-011267.step1.auth-only.json; step 2: test_data/TD-TC-011267.step2.completion.json; step 3: test_data/TD-TC-011267.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011268 |  | PASS | step 1: test_data/TD-TC-011268.step1.auth-only.json; step 2: test_data/TD-TC-011268.step2.completion.json; step 3: test_data/TD-TC-011268.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011269 |  | PASS | step 1: test_data/TD-TC-011269.step1.auth-only.json; step 2: test_data/TD-TC-011269.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011270 |  | PASS | step 1: test_data/TD-TC-011270.step1.auth-only.json; step 2: test_data/TD-TC-011270.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011271 |  | PASS | step 1: test_data/TD-TC-011271.step1.auth-only.json; step 2: test_data/TD-TC-011271.step2.completion.json; step 3: test_data/TD-TC-011271.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011272 |  | PASS | step 1: test_data/TD-TC-011272.step1.auth-only.json; step 2: test_data/TD-TC-011272.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011273 |  | PASS | step 1: test_data/TD-TC-011273.step1.auth-only.json; step 2: test_data/TD-TC-011273.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-011274 |  | PASS | test_data/TD-TC-011274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011192 |  | PASS | test_data/TD-TC-011192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011193 |  | PASS | test_data/TD-TC-011193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011194 |  | PASS | step 1: test_data/TD-TC-011194.step1.auth-only.json; step 2: test_data/TD-TC-011194.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011195 |  | PASS | step 1: test_data/TD-TC-011195.step1.auth-only.json; step 2: test_data/TD-TC-011195.step2.completion.json; step 3: test_data/TD-TC-011195.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011196 |  | PASS | step 1: test_data/TD-TC-011196.step1.auth-only.json; step 2: test_data/TD-TC-011196.step2.completion.json; step 3: test_data/TD-TC-011196.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011197 |  | PASS | step 1: test_data/TD-TC-011197.step1.auth-only.json; step 2: test_data/TD-TC-011197.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011198 |  | PASS | step 1: test_data/TD-TC-011198.step1.auth-only.json; step 2: test_data/TD-TC-011198.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011199 |  | PASS | step 1: test_data/TD-TC-011199.step1.auth-only.json; step 2: test_data/TD-TC-011199.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011200 |  | PASS | step 1: test_data/TD-TC-011200.step1.auth-only.json; step 2: test_data/TD-TC-011200.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011201 |  | PASS | step 1: test_data/TD-TC-011201.step1.auth-only.json; step 2: test_data/TD-TC-011201.step2.completion.json; step 3: test_data/TD-TC-011201.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011202 |  | PASS | step 1: test_data/TD-TC-011202.step1.auth-only.json; step 2: test_data/TD-TC-011202.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011203 |  | PASS | test_data/TD-TC-011203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-011204 |  | PASS | step 1: test_data/TD-TC-011204.step1.auth-only.json; step 2: test_data/TD-TC-011204.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011206 |  | PASS | test_data/TD-TC-011206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011207 |  | PASS | test_data/TD-TC-011207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011208 |  | PASS | step 1: test_data/TD-TC-011208.step1.auth-only.json; step 2: test_data/TD-TC-011208.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011209 |  | PASS | step 1: test_data/TD-TC-011209.step1.auth-only.json; step 2: test_data/TD-TC-011209.step2.completion.json; step 3: test_data/TD-TC-011209.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011210 |  | PASS | step 1: test_data/TD-TC-011210.step1.auth-only.json; step 2: test_data/TD-TC-011210.step2.completion.json; step 3: test_data/TD-TC-011210.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011211 |  | PASS | step 1: test_data/TD-TC-011211.step1.auth-only.json; step 2: test_data/TD-TC-011211.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011212 |  | PASS | step 1: test_data/TD-TC-011212.step1.auth-only.json; step 2: test_data/TD-TC-011212.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011213 |  | PASS | step 1: test_data/TD-TC-011213.step1.auth-only.json; step 2: test_data/TD-TC-011213.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011214 |  | PASS | step 1: test_data/TD-TC-011214.step1.auth-only.json; step 2: test_data/TD-TC-011214.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011215 |  | PASS | step 1: test_data/TD-TC-011215.step1.auth-only.json; step 2: test_data/TD-TC-011215.step2.completion.json; step 3: test_data/TD-TC-011215.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011216 |  | PASS | step 1: test_data/TD-TC-011216.step1.auth-only.json; step 2: test_data/TD-TC-011216.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011217 |  | PASS | test_data/TD-TC-011217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-011218 |  | PASS | step 1: test_data/TD-TC-011218.step1.auth-only.json; step 2: test_data/TD-TC-011218.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011253 |  | PASS | test_data/TD-TC-011253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011254 |  | PASS | test_data/TD-TC-011254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011255 |  | PASS | step 1: test_data/TD-TC-011255.step1.auth-only.json; step 2: test_data/TD-TC-011255.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011256 |  | PASS | step 1: test_data/TD-TC-011256.step1.auth-only.json; step 2: test_data/TD-TC-011256.step2.completion.json; step 3: test_data/TD-TC-011256.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011257 |  | PASS | step 1: test_data/TD-TC-011257.step1.auth-only.json; step 2: test_data/TD-TC-011257.step2.completion.json; step 3: test_data/TD-TC-011257.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011258 |  | PASS | step 1: test_data/TD-TC-011258.step1.auth-only.json; step 2: test_data/TD-TC-011258.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011259 |  | PASS | step 1: test_data/TD-TC-011259.step1.auth-only.json; step 2: test_data/TD-TC-011259.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011260 |  | PASS | step 1: test_data/TD-TC-011260.step1.auth-only.json; step 2: test_data/TD-TC-011260.step2.completion.json; step 3: test_data/TD-TC-011260.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011261 |  | PASS | step 1: test_data/TD-TC-011261.step1.auth-only.json; step 2: test_data/TD-TC-011261.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011262 |  | PASS | step 1: test_data/TD-TC-011262.step1.auth-only.json; step 2: test_data/TD-TC-011262.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-011263 |  | PASS | test_data/TD-TC-011263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011220 |  | PASS | test_data/TD-TC-011220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011221 |  | PASS | test_data/TD-TC-011221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011222 |  | PASS | step 1: test_data/TD-TC-011222.step1.auth-only.json; step 2: test_data/TD-TC-011222.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011223 |  | PASS | step 1: test_data/TD-TC-011223.step1.auth-only.json; step 2: test_data/TD-TC-011223.step2.completion.json; step 3: test_data/TD-TC-011223.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011224 |  | PASS | step 1: test_data/TD-TC-011224.step1.auth-only.json; step 2: test_data/TD-TC-011224.step2.completion.json; step 3: test_data/TD-TC-011224.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011225 |  | PASS | step 1: test_data/TD-TC-011225.step1.auth-only.json; step 2: test_data/TD-TC-011225.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011226 |  | PASS | step 1: test_data/TD-TC-011226.step1.auth-only.json; step 2: test_data/TD-TC-011226.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011227 |  | PASS | step 1: test_data/TD-TC-011227.step1.auth-only.json; step 2: test_data/TD-TC-011227.step2.completion.json; step 3: test_data/TD-TC-011227.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011228 |  | PASS | step 1: test_data/TD-TC-011228.step1.auth-only.json; step 2: test_data/TD-TC-011228.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-011229 |  | PASS | step 1: test_data/TD-TC-011229.step1.auth-only.json; step 2: test_data/TD-TC-011229.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011242 |  | PASS | test_data/TD-TC-011242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011243 |  | PASS | test_data/TD-TC-011243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011244 |  | PASS | step 1: test_data/TD-TC-011244.step1.auth-only.json; step 2: test_data/TD-TC-011244.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011245 |  | PASS | step 1: test_data/TD-TC-011245.step1.auth-only.json; step 2: test_data/TD-TC-011245.step2.completion.json; step 3: test_data/TD-TC-011245.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011246 |  | PASS | step 1: test_data/TD-TC-011246.step1.auth-only.json; step 2: test_data/TD-TC-011246.step2.completion.json; step 3: test_data/TD-TC-011246.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011247 |  | PASS | step 1: test_data/TD-TC-011247.step1.auth-only.json; step 2: test_data/TD-TC-011247.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011248 |  | PASS | step 1: test_data/TD-TC-011248.step1.auth-only.json; step 2: test_data/TD-TC-011248.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011249 |  | PASS | step 1: test_data/TD-TC-011249.step1.auth-only.json; step 2: test_data/TD-TC-011249.step2.completion.json; step 3: test_data/TD-TC-011249.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011250 |  | PASS | step 1: test_data/TD-TC-011250.step1.auth-only.json; step 2: test_data/TD-TC-011250.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011251 |  | PASS | step 1: test_data/TD-TC-011251.step1.auth-only.json; step 2: test_data/TD-TC-011251.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL | business_scenario | request | TC-011252 |  | PASS | test_data/TD-TC-011252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011275 |  | PASS | test_data/TD-TC-011275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011276 |  | PASS | test_data/TD-TC-011276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011277 |  | PASS | step 1: test_data/TD-TC-011277.step1.moto-auth-only.json; step 2: test_data/TD-TC-011277.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011278 |  | PASS | step 1: test_data/TD-TC-011278.step1.moto-auth-only.json; step 2: test_data/TD-TC-011278.step2.completion.json; step 3: test_data/TD-TC-011278.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011279 |  | PASS | step 1: test_data/TD-TC-011279.step1.moto-auth-only.json; step 2: test_data/TD-TC-011279.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011280 |  | PASS | step 1: test_data/TD-TC-011280.step1.moto-auth-only.json; step 2: test_data/TD-TC-011280.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011281 |  | PASS | test_data/TD-TC-011281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011282 |  | PASS | test_data/TD-TC-011282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011283 |  | PASS | test_data/TD-TC-011283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011284 |  | PASS | test_data/TD-TC-011284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011285 |  | PASS | test_data/TD-TC-011285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011286 |  | PASS | test_data/TD-TC-011286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011287 |  | PASS | test_data/TD-TC-011287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-011288 |  | PASS | test_data/TD-TC-011288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011181 |  | PASS | test_data/TD-TC-011181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011182 |  | PASS | test_data/TD-TC-011182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011183 |  | PASS | step 1: test_data/TD-TC-011183.step1.moto-purchase.json; step 2: test_data/TD-TC-011183.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011184 |  | PASS | step 1: test_data/TD-TC-011184.step1.moto-purchase.json; step 2: test_data/TD-TC-011184.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011185 |  | PASS | step 1: test_data/TD-TC-011185.step1.moto-purchase.json; step 2: test_data/TD-TC-011185.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011186 |  | PASS | step 1: test_data/TD-TC-011186.step1.moto-purchase.json; step 2: test_data/TD-TC-011186.step2.timeout-reversal.json; step 3: test_data/TD-TC-011186.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011187 |  | PASS | step 1: test_data/TD-TC-011187.step1.moto-purchase.json; step 2: test_data/TD-TC-011187.step2.moto-reversal.json; step 3: test_data/TD-TC-011187.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011188 |  | PASS | step 1: test_data/TD-TC-011188.step1.moto-purchase.json; step 2: test_data/TD-TC-011188.step2.timeout-reversal.json; step 3: test_data/TD-TC-011188.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011189 |  | PASS | step 1: test_data/TD-TC-011189.step1.moto-purchase.json; step 2: test_data/TD-TC-011189.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011190 |  | PASS | test_data/TD-TC-011190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-011191 |  | PASS | test_data/TD-TC-011191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011055 |  | PASS | test_data/TD-TC-011055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011056 |  | PASS | test_data/TD-TC-011056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011058 |  | PASS | test_data/TD-TC-011058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011059 |  | PASS | test_data/TD-TC-011059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011060 |  | PASS | test_data/TD-TC-011060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011062 |  | PASS | test_data/TD-TC-011062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011063 |  | PASS | test_data/TD-TC-011063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011067 |  | PASS | test_data/TD-TC-011067.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011068 |  | PASS | test_data/TD-TC-011068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011069 |  | PASS | test_data/TD-TC-011069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011070 |  | PASS | step 1: test_data/TD-TC-011070.step1.purchase.json; step 2: test_data/TD-TC-011070.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011071 |  | PASS | step 1: test_data/TD-TC-011071.step1.purchase.json; step 2: test_data/TD-TC-011071.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011072 |  | PASS | step 1: test_data/TD-TC-011072.step1.purchase.json; step 2: test_data/TD-TC-011072.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011073 |  | PASS | step 1: test_data/TD-TC-011073.step1.purchase.json; step 2: test_data/TD-TC-011073.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011074 |  | PASS | step 1: test_data/TD-TC-011074.step1.purchase.json; step 2: test_data/TD-TC-011074.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011075 |  | PASS | step 1: test_data/TD-TC-011075.step1.purchase.json; step 2: test_data/TD-TC-011075.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011076 |  | PASS | step 1: test_data/TD-TC-011076.step1.purchase.json; step 2: test_data/TD-TC-011076.step2.timeout-reversal.json; step 3: test_data/TD-TC-011076.step3.timeout-reversal.json; step 4: test_data/TD-TC-011076.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011077 |  | PASS | step 1: test_data/TD-TC-011077.step1.purchase.json; step 2: test_data/TD-TC-011077.step2.reversal.json; step 3: test_data/TD-TC-011077.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011078 |  | PASS | step 1: test_data/TD-TC-011078.step1.purchase.json; step 2: test_data/TD-TC-011078.step2.timeout-reversal.json; step 3: test_data/TD-TC-011078.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011079 |  | PASS | step 1: test_data/TD-TC-011079.step1.purchase.json; step 2: test_data/TD-TC-011079.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011082 |  | PASS | test_data/TD-TC-011082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011083 |  | PASS | test_data/TD-TC-011083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011085 |  | PASS | test_data/TD-TC-011085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011149 |  | PASS | test_data/TD-TC-011149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011150 |  | PASS | test_data/TD-TC-011150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011152 |  | PASS | test_data/TD-TC-011152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011153 |  | PASS | test_data/TD-TC-011153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011154 |  | PASS | test_data/TD-TC-011154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011156 |  | PASS | test_data/TD-TC-011156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011157 |  | PASS | test_data/TD-TC-011157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011161 |  | PASS | test_data/TD-TC-011161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011162 |  | PASS | test_data/TD-TC-011162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011163 |  | PASS | test_data/TD-TC-011163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011164 |  | PASS | test_data/TD-TC-011164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011165 |  | PASS | step 1: test_data/TD-TC-011165.step1.purchase.json; step 2: test_data/TD-TC-011165.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011166 |  | PASS | step 1: test_data/TD-TC-011166.step1.purchase.json; step 2: test_data/TD-TC-011166.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011167 |  | PASS | step 1: test_data/TD-TC-011167.step1.purchase.json; step 2: test_data/TD-TC-011167.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011168 |  | PASS | step 1: test_data/TD-TC-011168.step1.purchase.json; step 2: test_data/TD-TC-011168.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011169 |  | PASS | step 1: test_data/TD-TC-011169.step1.purchase.json; step 2: test_data/TD-TC-011169.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011170 |  | PASS | step 1: test_data/TD-TC-011170.step1.purchase.json; step 2: test_data/TD-TC-011170.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011171 |  | PASS | step 1: test_data/TD-TC-011171.step1.purchase.json; step 2: test_data/TD-TC-011171.step2.timeout-reversal.json; step 3: test_data/TD-TC-011171.step3.timeout-reversal.json; step 4: test_data/TD-TC-011171.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011172 |  | PASS | step 1: test_data/TD-TC-011172.step1.purchase.json; step 2: test_data/TD-TC-011172.step2.reversal.json; step 3: test_data/TD-TC-011172.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011173 |  | PASS | step 1: test_data/TD-TC-011173.step1.purchase.json; step 2: test_data/TD-TC-011173.step2.timeout-reversal.json; step 3: test_data/TD-TC-011173.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011174 |  | PASS | step 1: test_data/TD-TC-011174.step1.purchase.json; step 2: test_data/TD-TC-011174.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011177 |  | PASS | test_data/TD-TC-011177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011178 |  | PASS | test_data/TD-TC-011178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-011180 |  | PASS | test_data/TD-TC-011180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010954 |  | PASS | test_data/TD-TC-010954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010955 |  | PASS | test_data/TD-TC-010955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010957 |  | PASS | test_data/TD-TC-010957.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010958 |  | PASS | test_data/TD-TC-010958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010959 |  | PASS | test_data/TD-TC-010959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010961 |  | PASS | test_data/TD-TC-010961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010962 |  | PASS | test_data/TD-TC-010962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010966 |  | PASS | test_data/TD-TC-010966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010967 |  | PASS | test_data/TD-TC-010967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010968 |  | PASS | test_data/TD-TC-010968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010969 |  | PASS | test_data/TD-TC-010969.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010971 |  | PASS | step 1: test_data/TD-TC-010971.step1.purchase.json; step 2: test_data/TD-TC-010971.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010972 |  | PASS | step 1: test_data/TD-TC-010972.step1.purchase.json; step 2: test_data/TD-TC-010972.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010973 |  | PASS | step 1: test_data/TD-TC-010973.step1.purchase.json; step 2: test_data/TD-TC-010973.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010974 |  | PASS | step 1: test_data/TD-TC-010974.step1.purchase.json; step 2: test_data/TD-TC-010974.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010975 |  | PASS | step 1: test_data/TD-TC-010975.step1.purchase.json; step 2: test_data/TD-TC-010975.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010976 |  | PASS | step 1: test_data/TD-TC-010976.step1.purchase.json; step 2: test_data/TD-TC-010976.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010977 |  | PASS | step 1: test_data/TD-TC-010977.step1.purchase.json; step 2: test_data/TD-TC-010977.step2.timeout-reversal.json; step 3: test_data/TD-TC-010977.step3.timeout-reversal.json; step 4: test_data/TD-TC-010977.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010978 |  | PASS | step 1: test_data/TD-TC-010978.step1.purchase.json; step 2: test_data/TD-TC-010978.step2.reversal.json; step 3: test_data/TD-TC-010978.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010979 |  | PASS | step 1: test_data/TD-TC-010979.step1.purchase.json; step 2: test_data/TD-TC-010979.step2.timeout-reversal.json; step 3: test_data/TD-TC-010979.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010980 |  | PASS | step 1: test_data/TD-TC-010980.step1.purchase.json; step 2: test_data/TD-TC-010980.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010984 |  | PASS | test_data/TD-TC-010984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-010986 |  | PASS | test_data/TD-TC-010986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-011359 |  | PASS | test_data/TD-TC-011359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-011361 |  | PASS | test_data/TD-TC-011361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010987 |  | PASS | test_data/TD-TC-010987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010988 |  | PASS | test_data/TD-TC-010988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010990 |  | PASS | test_data/TD-TC-010990.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010991 |  | PASS | test_data/TD-TC-010991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010992 |  | PASS | test_data/TD-TC-010992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010994 |  | PASS | test_data/TD-TC-010994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010995 |  | PASS | test_data/TD-TC-010995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-010999 |  | PASS | test_data/TD-TC-010999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011000 |  | PASS | test_data/TD-TC-011000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011001 |  | PASS | test_data/TD-TC-011001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011003 |  | PASS | step 1: test_data/TD-TC-011003.step1.purchase.json; step 2: test_data/TD-TC-011003.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011004 |  | PASS | step 1: test_data/TD-TC-011004.step1.purchase.json; step 2: test_data/TD-TC-011004.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011005 |  | PASS | step 1: test_data/TD-TC-011005.step1.purchase.json; step 2: test_data/TD-TC-011005.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011006 |  | PASS | step 1: test_data/TD-TC-011006.step1.purchase.json; step 2: test_data/TD-TC-011006.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011007 |  | PASS | step 1: test_data/TD-TC-011007.step1.purchase.json; step 2: test_data/TD-TC-011007.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011008 |  | PASS | step 1: test_data/TD-TC-011008.step1.purchase.json; step 2: test_data/TD-TC-011008.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011009 |  | PASS | step 1: test_data/TD-TC-011009.step1.purchase.json; step 2: test_data/TD-TC-011009.step2.timeout-reversal.json; step 3: test_data/TD-TC-011009.step3.timeout-reversal.json; step 4: test_data/TD-TC-011009.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011010 |  | PASS | step 1: test_data/TD-TC-011010.step1.purchase.json; step 2: test_data/TD-TC-011010.step2.reversal.json; step 3: test_data/TD-TC-011010.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011011 |  | PASS | step 1: test_data/TD-TC-011011.step1.purchase.json; step 2: test_data/TD-TC-011011.step2.timeout-reversal.json; step 3: test_data/TD-TC-011011.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011012 |  | PASS | step 1: test_data/TD-TC-011012.step1.purchase.json; step 2: test_data/TD-TC-011012.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011016 |  | PASS | test_data/TD-TC-011016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011018 |  | PASS | test_data/TD-TC-011018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-011358 |  | PASS | test_data/TD-TC-011358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011118 |  | PASS | test_data/TD-TC-011118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011119 |  | PASS | test_data/TD-TC-011119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011121 |  | PASS | test_data/TD-TC-011121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011122 |  | PASS | test_data/TD-TC-011122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011123 |  | PASS | test_data/TD-TC-011123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011125 |  | PASS | test_data/TD-TC-011125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011126 |  | PASS | test_data/TD-TC-011126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011130 |  | PASS | test_data/TD-TC-011130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011131 |  | PASS | test_data/TD-TC-011131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011132 |  | PASS | test_data/TD-TC-011132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011133 |  | PASS | step 1: test_data/TD-TC-011133.step1.purchase.json; step 2: test_data/TD-TC-011133.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011134 |  | PASS | step 1: test_data/TD-TC-011134.step1.purchase.json; step 2: test_data/TD-TC-011134.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011135 |  | PASS | step 1: test_data/TD-TC-011135.step1.purchase.json; step 2: test_data/TD-TC-011135.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011136 |  | PASS | step 1: test_data/TD-TC-011136.step1.purchase.json; step 2: test_data/TD-TC-011136.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011137 |  | PASS | step 1: test_data/TD-TC-011137.step1.purchase.json; step 2: test_data/TD-TC-011137.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011138 |  | PASS | step 1: test_data/TD-TC-011138.step1.purchase.json; step 2: test_data/TD-TC-011138.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011139 |  | PASS | step 1: test_data/TD-TC-011139.step1.purchase.json; step 2: test_data/TD-TC-011139.step2.timeout-reversal.json; step 3: test_data/TD-TC-011139.step3.timeout-reversal.json; step 4: test_data/TD-TC-011139.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011140 |  | PASS | step 1: test_data/TD-TC-011140.step1.purchase.json; step 2: test_data/TD-TC-011140.step2.reversal.json; step 3: test_data/TD-TC-011140.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011141 |  | PASS | step 1: test_data/TD-TC-011141.step1.purchase.json; step 2: test_data/TD-TC-011141.step2.timeout-reversal.json; step 3: test_data/TD-TC-011141.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011142 |  | PASS | step 1: test_data/TD-TC-011142.step1.purchase.json; step 2: test_data/TD-TC-011142.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011145 |  | PASS | test_data/TD-TC-011145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011146 |  | PASS | test_data/TD-TC-011146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-011148 |  | PASS | test_data/TD-TC-011148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011019 |  | PASS | test_data/TD-TC-011019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011020 |  | PASS | test_data/TD-TC-011020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011022 |  | PASS | test_data/TD-TC-011022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011023 |  | PASS | test_data/TD-TC-011023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011024 |  | PASS | test_data/TD-TC-011024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011026 |  | PASS | test_data/TD-TC-011026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011027 |  | PASS | test_data/TD-TC-011027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011031 |  | PASS | test_data/TD-TC-011031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011032 |  | PASS | test_data/TD-TC-011032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011033 |  | PASS | test_data/TD-TC-011033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011034 |  | PASS | test_data/TD-TC-011034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011035 |  | PASS | test_data/TD-TC-011035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011036 |  | PASS | test_data/TD-TC-011036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011037 |  | PASS | step 1: test_data/TD-TC-011037.step1.purchase.json; step 2: test_data/TD-TC-011037.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011038 |  | PASS | step 1: test_data/TD-TC-011038.step1.purchase.json; step 2: test_data/TD-TC-011038.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011039 |  | PASS | step 1: test_data/TD-TC-011039.step1.purchase.json; step 2: test_data/TD-TC-011039.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011040 |  | PASS | step 1: test_data/TD-TC-011040.step1.purchase.json; step 2: test_data/TD-TC-011040.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011041 |  | PASS | step 1: test_data/TD-TC-011041.step1.purchase.json; step 2: test_data/TD-TC-011041.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011042 |  | PASS | step 1: test_data/TD-TC-011042.step1.purchase.json; step 2: test_data/TD-TC-011042.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011043 |  | PASS | step 1: test_data/TD-TC-011043.step1.purchase.json; step 2: test_data/TD-TC-011043.step2.timeout-reversal.json; step 3: test_data/TD-TC-011043.step3.timeout-reversal.json; step 4: test_data/TD-TC-011043.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011044 |  | PASS | step 1: test_data/TD-TC-011044.step1.purchase.json; step 2: test_data/TD-TC-011044.step2.reversal.json; step 3: test_data/TD-TC-011044.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011045 |  | PASS | step 1: test_data/TD-TC-011045.step1.purchase.json; step 2: test_data/TD-TC-011045.step2.timeout-reversal.json; step 3: test_data/TD-TC-011045.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011046 |  | PASS | step 1: test_data/TD-TC-011046.step1.purchase.json; step 2: test_data/TD-TC-011046.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011050 |  | PASS | test_data/TD-TC-011050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011052 |  | PASS | test_data/TD-TC-011052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011053 |  | PASS | test_data/TD-TC-011053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-011054 |  | PASS | test_data/TD-TC-011054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011086 |  | PASS | test_data/TD-TC-011086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011087 |  | PASS | test_data/TD-TC-011087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011089 |  | PASS | test_data/TD-TC-011089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011090 |  | PASS | test_data/TD-TC-011090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011091 |  | PASS | test_data/TD-TC-011091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011093 |  | PASS | test_data/TD-TC-011093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011094 |  | PASS | test_data/TD-TC-011094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011098 |  | PASS | test_data/TD-TC-011098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011099 |  | PASS | test_data/TD-TC-011099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011100 |  | PASS | test_data/TD-TC-011100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011101 |  | PASS | test_data/TD-TC-011101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011102 |  | PASS | step 1: test_data/TD-TC-011102.step1.purchase.json; step 2: test_data/TD-TC-011102.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011103 |  | PASS | step 1: test_data/TD-TC-011103.step1.purchase.json; step 2: test_data/TD-TC-011103.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011104 |  | PASS | step 1: test_data/TD-TC-011104.step1.purchase.json; step 2: test_data/TD-TC-011104.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011105 |  | PASS | step 1: test_data/TD-TC-011105.step1.purchase.json; step 2: test_data/TD-TC-011105.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011106 |  | PASS | step 1: test_data/TD-TC-011106.step1.purchase.json; step 2: test_data/TD-TC-011106.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011107 |  | PASS | step 1: test_data/TD-TC-011107.step1.purchase.json; step 2: test_data/TD-TC-011107.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011108 |  | PASS | step 1: test_data/TD-TC-011108.step1.purchase.json; step 2: test_data/TD-TC-011108.step2.timeout-reversal.json; step 3: test_data/TD-TC-011108.step3.timeout-reversal.json; step 4: test_data/TD-TC-011108.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011109 |  | PASS | step 1: test_data/TD-TC-011109.step1.purchase.json; step 2: test_data/TD-TC-011109.step2.reversal.json; step 3: test_data/TD-TC-011109.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011110 |  | PASS | step 1: test_data/TD-TC-011110.step1.purchase.json; step 2: test_data/TD-TC-011110.step2.timeout-reversal.json; step 3: test_data/TD-TC-011110.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011111 |  | PASS | step 1: test_data/TD-TC-011111.step1.purchase.json; step 2: test_data/TD-TC-011111.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011114 |  | PASS | test_data/TD-TC-011114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011115 |  | PASS | test_data/TD-TC-011115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL | business_scenario | request | TC-011117 |  | PASS | test_data/TD-TC-011117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011309 |  | PASS | test_data/TD-TC-011309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011310 |  | PASS | test_data/TD-TC-011310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011311 |  | PASS | step 1: test_data/TD-TC-011311.step1.return.json; step 2: test_data/TD-TC-011311.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011312 |  | PASS | step 1: test_data/TD-TC-011312.step1.return.json; step 2: test_data/TD-TC-011312.step2.void-return.json; step 3: test_data/TD-TC-011312.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011313 |  | PASS | step 1: test_data/TD-TC-011313.step1.return.json; step 2: test_data/TD-TC-011313.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-011314 |  | PASS | test_data/TD-TC-011314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011327 |  | PASS | test_data/TD-TC-011327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011328 |  | PASS | test_data/TD-TC-011328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011329 |  | PASS | step 1: test_data/TD-TC-011329.step1.return.json; step 2: test_data/TD-TC-011329.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011330 |  | PASS | step 1: test_data/TD-TC-011330.step1.return.json; step 2: test_data/TD-TC-011330.step2.void-return.json; step 3: test_data/TD-TC-011330.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011331 |  | PASS | step 1: test_data/TD-TC-011331.step1.return.json; step 2: test_data/TD-TC-011331.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-011332 |  | PASS | test_data/TD-TC-011332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011289 |  | PASS | test_data/TD-TC-011289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011290 |  | PASS | test_data/TD-TC-011290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011291 |  | PASS | step 1: test_data/TD-TC-011291.step1.return.json; step 2: test_data/TD-TC-011291.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011292 |  | PASS | step 1: test_data/TD-TC-011292.step1.return.json; step 2: test_data/TD-TC-011292.step2.void-return.json; step 3: test_data/TD-TC-011292.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011293 |  | PASS | step 1: test_data/TD-TC-011293.step1.return.json; step 2: test_data/TD-TC-011293.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011294 |  | PASS | test_data/TD-TC-011294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011356 |  | PASS | test_data/TD-TC-011356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011357 |  | PASS | test_data/TD-TC-011357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT | business_scenario | request | TC-011360 |  | PASS | test_data/TD-TC-011360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011296 |  | PASS | test_data/TD-TC-011296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011297 |  | PASS | test_data/TD-TC-011297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011298 |  | PASS | step 1: test_data/TD-TC-011298.step1.return.json; step 2: test_data/TD-TC-011298.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011299 |  | PASS | step 1: test_data/TD-TC-011299.step1.return.json; step 2: test_data/TD-TC-011299.step2.void-return.json; step 3: test_data/TD-TC-011299.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011300 |  | PASS | step 1: test_data/TD-TC-011300.step1.return.json; step 2: test_data/TD-TC-011300.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-011301 |  | PASS | test_data/TD-TC-011301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK | business_scenario | request | TC-011321 |  | PASS | test_data/TD-TC-011321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK | business_scenario | request | TC-011322 |  | PASS | test_data/TD-TC-011322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK | business_scenario | request | TC-011323 |  | PASS | step 1: test_data/TD-TC-011323.step1.return.json; step 2: test_data/TD-TC-011323.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK | business_scenario | request | TC-011324 |  | PASS | step 1: test_data/TD-TC-011324.step1.return.json; step 2: test_data/TD-TC-011324.step2.void-return.json; step 3: test_data/TD-TC-011324.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK | business_scenario | request | TC-011325 |  | PASS | step 1: test_data/TD-TC-011325.step1.return.json; step 2: test_data/TD-TC-011325.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK | business_scenario | request | TC-011326 |  | PASS | test_data/TD-TC-011326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE | business_scenario | request | TC-011303 |  | PASS | test_data/TD-TC-011303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE | business_scenario | request | TC-011304 |  | PASS | test_data/TD-TC-011304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE | business_scenario | request | TC-011305 |  | PASS | step 1: test_data/TD-TC-011305.step1.return.json; step 2: test_data/TD-TC-011305.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE | business_scenario | request | TC-011306 |  | PASS | step 1: test_data/TD-TC-011306.step1.return.json; step 2: test_data/TD-TC-011306.step2.void-return.json; step 3: test_data/TD-TC-011306.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE | business_scenario | request | TC-011307 |  | PASS | step 1: test_data/TD-TC-011307.step1.return.json; step 2: test_data/TD-TC-011307.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL | business_scenario | request | TC-011315 |  | PASS | test_data/TD-TC-011315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL | business_scenario | request | TC-011316 |  | PASS | test_data/TD-TC-011316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL | business_scenario | request | TC-011317 |  | PASS | step 1: test_data/TD-TC-011317.step1.return.json; step 2: test_data/TD-TC-011317.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL | business_scenario | request | TC-011318 |  | PASS | step 1: test_data/TD-TC-011318.step1.return.json; step 2: test_data/TD-TC-011318.step2.void-return.json; step 3: test_data/TD-TC-011318.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL | business_scenario | request | TC-011319 |  | PASS | step 1: test_data/TD-TC-011319.step1.return.json; step 2: test_data/TD-TC-011319.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL | business_scenario | request | TC-011320 |  | PASS | test_data/TD-TC-011320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-9A66DDDE | BUYPASS ATL105 Sun Oil Proprietary | TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-9A66DDDE — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Sun Oil Proprietary
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011339** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe — TC-011339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011339.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011340** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe — TC-011340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011340.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011341** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe — TC-011341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011341.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011341.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011341.step2.totals.json`
  - **TC-011342** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe — TC-011342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011342.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011351** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011351.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011352** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011352.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011353** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011353.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011353.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011353.step2.totals.json`
  - **TC-011354** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device — TC-011354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011354.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011347** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback — TC-011347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011347.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011348** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback — TC-011348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011348.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011349** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback — TC-011349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011349.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011349.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011349.step2.totals.json`
  - **TC-011350** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback — TC-011350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011350.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011333** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe — TC-011333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011333.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011334** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe — TC-011334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011334.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011335** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe — TC-011335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011335.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011335.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011335.step2.totals.json`
  - **TC-011336** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe — TC-011336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011336.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011337** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe — TC-011337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011337.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011338** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe — TC-011338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011338.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011343** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed — TC-011343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011343.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011344** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed — TC-011344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011344.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-011345** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed — TC-011345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011345.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-011345.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011345.step2.totals.json`
  - **TC-011346** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed — TC-011346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011346.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011231** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011231.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011232** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011232.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011233** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011233.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011233.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011233.step2.completion.json`
  - **TC-011234** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011234.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011234.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011234.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011234.step3.reversal.json`
  - **TC-011235** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011235.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011235.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011235.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011235.step3.timeout-reversal.json`
  - **TC-011236** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011236.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011236.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011236.step2.completion.json`
  - **TC-011237** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011237.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011237.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011237.step2.completion.json`
  - **TC-011238** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011238.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011238.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011238.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011238.step3.totals.json`
  - **TC-011239** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011239.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011239.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011239.step2.totals.json`
  - **TC-011240** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011240.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011240.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011240.step2.completion.json`
  - **TC-011241** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe — TC-011241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011241.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011264** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011264.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011265** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011265.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011266** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011266.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011266.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011266.step2.completion.json`
  - **TC-011267** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011267.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011267.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011267.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011267.step3.reversal.json`
  - **TC-011268** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011268.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011268.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011268.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011268.step3.timeout-reversal.json`
  - **TC-011269** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011269.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011269.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011269.step2.completion.json`
  - **TC-011270** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011270.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011270.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011270.step2.completion.json`
  - **TC-011271** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011271.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011271.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011271.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011271.step3.totals.json`
  - **TC-011272** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011272.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011272.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011272.step2.totals.json`
  - **TC-011273** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011273.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011273.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011273.step2.completion.json`
  - **TC-011274** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-011274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011274.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011192** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011192.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011193** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011193.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011194** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011194.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011194.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011194.step2.completion.json`
  - **TC-011195** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011195.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011195.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011195.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011195.step3.reversal.json`
  - **TC-011196** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011196.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011196.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011196.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011196.step3.timeout-reversal.json`
  - **TC-011197** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011197.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011197.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011197.step2.completion.json`
  - **TC-011198** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011198.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011198.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011198.step2.completion.json`
  - **TC-011199** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011199.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011199.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011199.step2.completion.json`
  - **TC-011200** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011200.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011200.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011200.step2.completion.json`
  - **TC-011201** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011201.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011201.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011201.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011201.step3.totals.json`
  - **TC-011202** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011202.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011202.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011202.step2.totals.json`
  - **TC-011203** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011203.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011204** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip — TC-011204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011204.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011204.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011204.step2.completion.json`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011206** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011206.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011207** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011207.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011208** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011208.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011208.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011208.step2.completion.json`
  - **TC-011209** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011209.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011209.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011209.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011209.step3.reversal.json`
  - **TC-011210** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011210.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011210.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011210.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011210.step3.timeout-reversal.json`
  - **TC-011211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011211.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011211.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011211.step2.completion.json`
  - **TC-011212** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011212.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011212.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011212.step2.completion.json`
  - **TC-011213** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011213.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011213.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011213.step2.completion.json`
  - **TC-011214** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011214.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011214.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011214.step2.completion.json`
  - **TC-011215** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011215.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011215.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011215.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011215.step3.totals.json`
  - **TC-011216** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011216.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011216.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011216.step2.totals.json`
  - **TC-011217** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011217.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011218** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip — TC-011218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011218.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011218.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011218.step2.completion.json`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011253** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011253.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011254** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011254.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011255** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011255.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011255.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011255.step2.completion.json`
  - **TC-011256** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011256.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011256.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011256.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011256.step3.reversal.json`
  - **TC-011257** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011257.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011257.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011257.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011257.step3.timeout-reversal.json`
  - **TC-011258** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011258.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011258.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011258.step2.completion.json`
  - **TC-011259** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011259.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011259.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011259.step2.completion.json`
  - **TC-011260** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011260.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011260.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011260.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011260.step3.totals.json`
  - **TC-011261** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011261.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011261.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011261.step2.totals.json`
  - **TC-011262** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011262.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011262.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011262.step2.completion.json`
  - **TC-011263** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback — TC-011263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011263.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011220** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011220.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011221** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011221.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011222** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011222.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011222.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011222.step2.completion.json`
  - **TC-011223** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011223.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011223.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011223.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011223.step3.reversal.json`
  - **TC-011224** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011224.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011224.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011224.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011224.step3.timeout-reversal.json`
  - **TC-011225** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011225.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011225.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011225.step2.completion.json`
  - **TC-011226** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011226.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011226.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011226.step2.completion.json`
  - **TC-011227** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011227.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011227.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011227.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011227.step3.totals.json`
  - **TC-011228** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011228.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011228.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011228.step2.totals.json`
  - **TC-011229** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe — TC-011229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011229.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011229.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011229.step2.completion.json`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011242** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011242.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011243** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011243.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011244** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011244.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011244.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011244.step2.completion.json`
  - **TC-011245** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011245.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011245.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011245.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-011245.step3.reversal.json`
  - **TC-011246** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011246.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011246.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011246.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011246.step3.timeout-reversal.json`
  - **TC-011247** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011247.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011247.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011247.step2.completion.json`
  - **TC-011248** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011248.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011248.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011248.step2.completion.json`
  - **TC-011249** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011249.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011249.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011249.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011249.step3.totals.json`
  - **TC-011250** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011250.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011250.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011250.step2.totals.json`
  - **TC-011251** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011251.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-011251.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-011251.step2.completion.json`
  - **TC-011252** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed — TC-011252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011252.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011275** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011275.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011276** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011276.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011277** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011277.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011277.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-011277.step2.completion.json`
  - **TC-011278** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011278.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011278.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-011278.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011278.step3.totals.json`
  - **TC-011279** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011279.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011279.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011279.step2.totals.json`
  - **TC-011280** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011280.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-011280.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-011280.step2.completion.json`
  - **TC-011281** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011281.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011282** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011282.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011283** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011283.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011284** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011284.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011285** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011285.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011286** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011286.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011287** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011287.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011288** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-011288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011288.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011181** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011181.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011182** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011182.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011183** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011183.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011183.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-011183.step2.moto-reversal.json`
  - **TC-011184** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011184.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011184.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011184.step2.timeout-reversal.json`
  - **TC-011185** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011185.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011185.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011185.step2.timeout-reversal.json`
  - **TC-011186** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011186.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011186.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011186.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011186.step3.moto-purchase.json`
  - **TC-011187** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011187.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011187.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-011187.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011187.step3.totals.json`
  - **TC-011188** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011188.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011188.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011188.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011188.step3.totals.json`
  - **TC-011189** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011189.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-011189.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011189.step2.totals.json`
  - **TC-011190** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011190.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011191** — BUYPASS ATL105 Sun Oil Proprietary Mail/Phone Purchase – Manual / Keyed — TC-011191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011191.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011055** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011055.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011056** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011056.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011058** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011058.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011059** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011059.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011060** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011060.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011062** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011062.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011063** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011063.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011067** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011067.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011068** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011068.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011069** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011069.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011070** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011070.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011070.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011070.step2.reversal.json`
  - **TC-011071** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011071.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011071.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011071.step2.timeout-reversal.json`
  - **TC-011072** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011072.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011072.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011072.step2.void.json`
  - **TC-011073** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011073.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011073.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011073.step2.timeout-reversal.json`
  - **TC-011074** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011074.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011074.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011074.step2.split-tender.json`
  - **TC-011075** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011075.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011075.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011075.step2.timeout-reversal.json`
  - **TC-011076** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011076.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011076.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011076.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011076.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011076.step4.timeout-reversal.json`
  - **TC-011077** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011077.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011077.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011077.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011077.step3.totals.json`
  - **TC-011078** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011078.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011078.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011078.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011078.step3.totals.json`
  - **TC-011079** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011079.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011079.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011079.step2.totals.json`
  - **TC-011082** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011083** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011083.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011085** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-011085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011085.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011149** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011149.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011150** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011150.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011152** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011152.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011153** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011153.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011154** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011154.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011156** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011156.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011157** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011157.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011161** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011161.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011162** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011163** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011163.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011164** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011164.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011165** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011165.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011165.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011165.step2.reversal.json`
  - **TC-011166** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011166.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011166.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011166.step2.timeout-reversal.json`
  - **TC-011167** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011167.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011167.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011167.step2.void.json`
  - **TC-011168** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011168.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011168.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011168.step2.timeout-reversal.json`
  - **TC-011169** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011169.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011169.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011169.step2.split-tender.json`
  - **TC-011170** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011170.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011170.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011170.step2.timeout-reversal.json`
  - **TC-011171** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011171.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011171.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011171.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011171.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011171.step4.timeout-reversal.json`
  - **TC-011172** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011172.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011172.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011172.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011172.step3.totals.json`
  - **TC-011173** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011173.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011173.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011173.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011173.step3.totals.json`
  - **TC-011174** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011174.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011174.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011174.step2.totals.json`
  - **TC-011177** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011177.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011178** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011178.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011180** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-011180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011180.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010954** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010954.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010955** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010955.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010957** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010957.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010958** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010958.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010959** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010959.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010961** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010961.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010962** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010962.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010966** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010966.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010967** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010967.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010968** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010968.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010969** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010969.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010971** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010971.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010971.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010971.step2.reversal.json`
  - **TC-010972** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010972.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010972.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010972.step2.timeout-reversal.json`
  - **TC-010973** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010973.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010973.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010973.step2.void.json`
  - **TC-010974** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010974.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010974.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010974.step2.timeout-reversal.json`
  - **TC-010975** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010975.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010975.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010975.step2.split-tender.json`
  - **TC-010976** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010976.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010976.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010976.step2.timeout-reversal.json`
  - **TC-010977** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010977.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010977.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010977.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010977.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010977.step4.timeout-reversal.json`
  - **TC-010978** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010978.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010978.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010978.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010978.step3.totals.json`
  - **TC-010979** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010979.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010979.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-010979.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010979.step3.totals.json`
  - **TC-010980** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010980.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010980.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010980.step2.totals.json`
  - **TC-010984** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010984.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010986** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-010986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010986.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011359** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-011359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011359.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011361** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip — TC-011361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011361.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010987** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010987.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010988** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010988.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010990** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010990.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010991** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010991.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010992** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010992.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010994** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010994.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010995** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010995.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010999** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-010999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010999.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011000** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011000.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011001** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011001.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011003** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011003.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011003.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011003.step2.reversal.json`
  - **TC-011004** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011004.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011004.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011004.step2.timeout-reversal.json`
  - **TC-011005** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011005.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011005.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011005.step2.void.json`
  - **TC-011006** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011006.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011006.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011006.step2.timeout-reversal.json`
  - **TC-011007** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011007.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011007.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011007.step2.split-tender.json`
  - **TC-011008** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011008.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011008.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011008.step2.timeout-reversal.json`
  - **TC-011009** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011009.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011009.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011009.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011009.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011009.step4.timeout-reversal.json`
  - **TC-011010** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011010.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011010.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011010.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011010.step3.totals.json`
  - **TC-011011** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011011.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011011.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011011.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011011.step3.totals.json`
  - **TC-011012** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011012.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011012.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011012.step2.totals.json`
  - **TC-011016** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011016.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011018** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011018.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011358** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip — TC-011358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011358.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011118** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011118.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011119** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011119.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011121** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011121.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011122** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011122.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011123** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011123.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011125** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011125.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011126** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011126.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011130** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011130.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011131** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011131.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011132** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011132.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011133** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011133.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011133.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011133.step2.reversal.json`
  - **TC-011134** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011134.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011134.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011134.step2.timeout-reversal.json`
  - **TC-011135** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011135.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011135.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011135.step2.void.json`
  - **TC-011136** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011136.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011136.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011136.step2.timeout-reversal.json`
  - **TC-011137** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011137.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011137.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011137.step2.split-tender.json`
  - **TC-011138** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011138.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011138.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011138.step2.timeout-reversal.json`
  - **TC-011139** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011139.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011139.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011139.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011139.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011139.step4.timeout-reversal.json`
  - **TC-011140** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011140.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011140.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011140.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011140.step3.totals.json`
  - **TC-011141** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011141.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011141.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011141.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011141.step3.totals.json`
  - **TC-011142** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011142.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011142.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011142.step2.totals.json`
  - **TC-011145** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011145.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011146** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011146.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011148** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback — TC-011148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011148.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011019** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011019.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011020** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011020.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011022** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011022.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011023** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011023.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011024** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011024.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011026** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011026.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011027** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011027.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011031** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011031.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011032** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011032.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011033** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011033.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011034** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011034.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011035** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011035.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011036** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011036.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011037** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011037.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011037.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011037.step2.reversal.json`
  - **TC-011038** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011038.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011038.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011038.step2.timeout-reversal.json`
  - **TC-011039** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011039.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011039.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011039.step2.void.json`
  - **TC-011040** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011040.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011040.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011040.step2.timeout-reversal.json`
  - **TC-011041** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011041.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011041.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011041.step2.split-tender.json`
  - **TC-011042** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011042.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011042.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011042.step2.timeout-reversal.json`
  - **TC-011043** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011043.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011043.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011043.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011043.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011043.step4.timeout-reversal.json`
  - **TC-011044** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011044.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011044.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011044.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011044.step3.totals.json`
  - **TC-011045** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011045.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011045.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011045.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011045.step3.totals.json`
  - **TC-011046** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011046.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011046.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011046.step2.totals.json`
  - **TC-011050** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011050.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011052** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011052.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011053** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011053.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011054** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe — TC-011054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011054.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011086** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011086.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011087** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011087.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011089** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011089.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011090** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011090.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011091** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011091.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011093** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011093.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011094** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011094.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011098** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011098.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011099** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011099.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011100** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011100.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011101** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011101.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011102** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011102.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011102.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011102.step2.reversal.json`
  - **TC-011103** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011103.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011103.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011103.step2.timeout-reversal.json`
  - **TC-011104** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011104.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011104.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-011104.step2.void.json`
  - **TC-011105** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011105.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011105.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011105.step2.timeout-reversal.json`
  - **TC-011106** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011106.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011106.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-011106.step2.split-tender.json`
  - **TC-011107** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011107.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011107.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011107.step2.timeout-reversal.json`
  - **TC-011108** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011108.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011108.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011108.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011108.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011108.step4.timeout-reversal.json`
  - **TC-011109** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011109.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011109.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-011109.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011109.step3.totals.json`
  - **TC-011110** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011110.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011110.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-011110.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011110.step3.totals.json`
  - **TC-011111** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011111.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-011111.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011111.step2.totals.json`
  - **TC-011114** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011114.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011115** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011115.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011117** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed — TC-011117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011117.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011309** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011309.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011310** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011310.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011311** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011311.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011311.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011311.step2.void-return.json`
  - **TC-011312** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011312.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011312.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011312.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011312.step3.totals.json`
  - **TC-011313** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011313.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011313.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011313.step2.totals.json`
  - **TC-011314** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-011314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011314.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011327** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011327.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011328** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011328.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011329** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011329.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011329.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011329.step2.void-return.json`
  - **TC-011330** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011330.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011330.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011330.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011330.step3.totals.json`
  - **TC-011331** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011331.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011331.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011331.step2.totals.json`
  - **TC-011332** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-011332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011332.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011289** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011289.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011290** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011290.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011291** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011291.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011291.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011291.step2.void-return.json`
  - **TC-011292** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011292.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011292.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011292.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011292.step3.totals.json`
  - **TC-011293** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011293.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011293.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011293.step2.totals.json`
  - **TC-011294** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011294.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011356** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011356.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-011357** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011357.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-011360** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip — TC-011360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011360.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011296** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip — TC-011296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011296.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011297** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip — TC-011297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011297.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011298** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip — TC-011298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011298.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011298.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011298.step2.void-return.json`
  - **TC-011299** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip — TC-011299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011299.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011299.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011299.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011299.step3.totals.json`
  - **TC-011300** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip — TC-011300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011300.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011300.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011300.step2.totals.json`
  - **TC-011301** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip — TC-011301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011301.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011321** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback — TC-011321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011321.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011322** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback — TC-011322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011322.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011323** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback — TC-011323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011323.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011323.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011323.step2.void-return.json`
  - **TC-011324** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback — TC-011324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011324.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011324.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011324.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011324.step3.totals.json`
  - **TC-011325** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback — TC-011325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011325.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011325.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011325.step2.totals.json`
  - **TC-011326** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback — TC-011326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011326.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011303** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe — TC-011303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011303.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011304** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe — TC-011304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011304.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-011305** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe — TC-011305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011305.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011305.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011305.step2.void-return.json`
  - **TC-011306** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe — TC-011306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011306.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011306.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011306.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011306.step3.totals.json`
  - **TC-011307** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe — TC-011307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011307.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011307.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011307.step2.totals.json`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-011315** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed — TC-011315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011315.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011316** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed — TC-011316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011316.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-011317** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed — TC-011317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011317.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011317.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011317.step2.void-return.json`
  - **TC-011318** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed — TC-011318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011318.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011318.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-011318.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-011318.step3.totals.json`
  - **TC-011319** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed — TC-011319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011319.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-011319.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-011319.step2.totals.json`
  - **TC-011320** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed — TC-011320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-011320.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SUN_OIL-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sun Oil Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
