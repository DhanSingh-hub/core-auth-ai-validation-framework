# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-74ddd2c883` · Filter `full-atl105` · Selection `{"network": ["SINCLAIR"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:18:53.460378+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:19:00.139738+00:00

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
| Total scenarios / test cases | 155 / 312 |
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
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022427 |  | PASS | test_data/TD-TC-022427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022428 |  | PASS | step 1: test_data/TD-TC-022428.step1.account-verification.json; step 2: test_data/TD-TC-022428.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022429 |  | PASS | test_data/TD-TC-022429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-022436 |  | PASS | test_data/TD-TC-022436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-022437 |  | PASS | step 1: test_data/TD-TC-022437.step1.account-verification.json; step 2: test_data/TD-TC-022437.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-022438 |  | PASS | test_data/TD-TC-022438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-022433 |  | PASS | test_data/TD-TC-022433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-022434 |  | PASS | step 1: test_data/TD-TC-022434.step1.account-verification.json; step 2: test_data/TD-TC-022434.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-022435 |  | PASS | test_data/TD-TC-022435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-022422 |  | PASS | test_data/TD-TC-022422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-022423 |  | PASS | step 1: test_data/TD-TC-022423.step1.account-verification.json; step 2: test_data/TD-TC-022423.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-022424 |  | PASS | test_data/TD-TC-022424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-022425 |  | PASS | test_data/TD-TC-022425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-022426 |  | PASS | test_data/TD-TC-022426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-022430 |  | PASS | test_data/TD-TC-022430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-022431 |  | PASS | step 1: test_data/TD-TC-022431.step1.account-verification.json; step 2: test_data/TD-TC-022431.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-022432 |  | PASS | test_data/TD-TC-022432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022332 |  | PASS | test_data/TD-TC-022332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022333 |  | PASS | step 1: test_data/TD-TC-022333.step1.auth-only.json; step 2: test_data/TD-TC-022333.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022334 |  | PASS | step 1: test_data/TD-TC-022334.step1.auth-only.json; step 2: test_data/TD-TC-022334.step2.completion.json; step 3: test_data/TD-TC-022334.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022335 |  | PASS | step 1: test_data/TD-TC-022335.step1.auth-only.json; step 2: test_data/TD-TC-022335.step2.completion.json; step 3: test_data/TD-TC-022335.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022336 |  | PASS | step 1: test_data/TD-TC-022336.step1.auth-only.json; step 2: test_data/TD-TC-022336.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022337 |  | PASS | step 1: test_data/TD-TC-022337.step1.auth-only.json; step 2: test_data/TD-TC-022337.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022338 |  | PASS | step 1: test_data/TD-TC-022338.step1.auth-only.json; step 2: test_data/TD-TC-022338.step2.completion.json; step 3: test_data/TD-TC-022338.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022339 |  | PASS | step 1: test_data/TD-TC-022339.step1.auth-only.json; step 2: test_data/TD-TC-022339.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022340 |  | PASS | step 1: test_data/TD-TC-022340.step1.auth-only.json; step 2: test_data/TD-TC-022340.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022341 |  | PASS | test_data/TD-TC-022341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022362 |  | PASS | test_data/TD-TC-022362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022363 |  | PASS | step 1: test_data/TD-TC-022363.step1.auth-only.json; step 2: test_data/TD-TC-022363.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022364 |  | PASS | step 1: test_data/TD-TC-022364.step1.auth-only.json; step 2: test_data/TD-TC-022364.step2.completion.json; step 3: test_data/TD-TC-022364.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022365 |  | PASS | step 1: test_data/TD-TC-022365.step1.auth-only.json; step 2: test_data/TD-TC-022365.step2.completion.json; step 3: test_data/TD-TC-022365.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022366 |  | PASS | step 1: test_data/TD-TC-022366.step1.auth-only.json; step 2: test_data/TD-TC-022366.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022367 |  | PASS | step 1: test_data/TD-TC-022367.step1.auth-only.json; step 2: test_data/TD-TC-022367.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022368 |  | PASS | step 1: test_data/TD-TC-022368.step1.auth-only.json; step 2: test_data/TD-TC-022368.step2.completion.json; step 3: test_data/TD-TC-022368.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022369 |  | PASS | step 1: test_data/TD-TC-022369.step1.auth-only.json; step 2: test_data/TD-TC-022369.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022370 |  | PASS | step 1: test_data/TD-TC-022370.step1.auth-only.json; step 2: test_data/TD-TC-022370.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022371 |  | PASS | test_data/TD-TC-022371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022296 |  | PASS | test_data/TD-TC-022296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022297 |  | PASS | step 1: test_data/TD-TC-022297.step1.auth-only.json; step 2: test_data/TD-TC-022297.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022298 |  | PASS | step 1: test_data/TD-TC-022298.step1.auth-only.json; step 2: test_data/TD-TC-022298.step2.completion.json; step 3: test_data/TD-TC-022298.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022299 |  | PASS | step 1: test_data/TD-TC-022299.step1.auth-only.json; step 2: test_data/TD-TC-022299.step2.completion.json; step 3: test_data/TD-TC-022299.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022300 |  | PASS | step 1: test_data/TD-TC-022300.step1.auth-only.json; step 2: test_data/TD-TC-022300.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022301 |  | PASS | step 1: test_data/TD-TC-022301.step1.auth-only.json; step 2: test_data/TD-TC-022301.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022302 |  | PASS | step 1: test_data/TD-TC-022302.step1.auth-only.json; step 2: test_data/TD-TC-022302.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022303 |  | PASS | step 1: test_data/TD-TC-022303.step1.auth-only.json; step 2: test_data/TD-TC-022303.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022304 |  | PASS | step 1: test_data/TD-TC-022304.step1.auth-only.json; step 2: test_data/TD-TC-022304.step2.completion.json; step 3: test_data/TD-TC-022304.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022305 |  | PASS | step 1: test_data/TD-TC-022305.step1.auth-only.json; step 2: test_data/TD-TC-022305.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022306 |  | PASS | test_data/TD-TC-022306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-022307 |  | PASS | step 1: test_data/TD-TC-022307.step1.auth-only.json; step 2: test_data/TD-TC-022307.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022309 |  | PASS | test_data/TD-TC-022309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022310 |  | PASS | step 1: test_data/TD-TC-022310.step1.auth-only.json; step 2: test_data/TD-TC-022310.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022311 |  | PASS | step 1: test_data/TD-TC-022311.step1.auth-only.json; step 2: test_data/TD-TC-022311.step2.completion.json; step 3: test_data/TD-TC-022311.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022312 |  | PASS | step 1: test_data/TD-TC-022312.step1.auth-only.json; step 2: test_data/TD-TC-022312.step2.completion.json; step 3: test_data/TD-TC-022312.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022313 |  | PASS | step 1: test_data/TD-TC-022313.step1.auth-only.json; step 2: test_data/TD-TC-022313.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022314 |  | PASS | step 1: test_data/TD-TC-022314.step1.auth-only.json; step 2: test_data/TD-TC-022314.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022315 |  | PASS | step 1: test_data/TD-TC-022315.step1.auth-only.json; step 2: test_data/TD-TC-022315.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022316 |  | PASS | step 1: test_data/TD-TC-022316.step1.auth-only.json; step 2: test_data/TD-TC-022316.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022317 |  | PASS | step 1: test_data/TD-TC-022317.step1.auth-only.json; step 2: test_data/TD-TC-022317.step2.completion.json; step 3: test_data/TD-TC-022317.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022318 |  | PASS | step 1: test_data/TD-TC-022318.step1.auth-only.json; step 2: test_data/TD-TC-022318.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022319 |  | PASS | test_data/TD-TC-022319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-022320 |  | PASS | step 1: test_data/TD-TC-022320.step1.auth-only.json; step 2: test_data/TD-TC-022320.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022352 |  | PASS | test_data/TD-TC-022352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022353 |  | PASS | step 1: test_data/TD-TC-022353.step1.auth-only.json; step 2: test_data/TD-TC-022353.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022354 |  | PASS | step 1: test_data/TD-TC-022354.step1.auth-only.json; step 2: test_data/TD-TC-022354.step2.completion.json; step 3: test_data/TD-TC-022354.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022355 |  | PASS | step 1: test_data/TD-TC-022355.step1.auth-only.json; step 2: test_data/TD-TC-022355.step2.completion.json; step 3: test_data/TD-TC-022355.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022356 |  | PASS | step 1: test_data/TD-TC-022356.step1.auth-only.json; step 2: test_data/TD-TC-022356.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022357 |  | PASS | step 1: test_data/TD-TC-022357.step1.auth-only.json; step 2: test_data/TD-TC-022357.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022358 |  | PASS | step 1: test_data/TD-TC-022358.step1.auth-only.json; step 2: test_data/TD-TC-022358.step2.completion.json; step 3: test_data/TD-TC-022358.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022359 |  | PASS | step 1: test_data/TD-TC-022359.step1.auth-only.json; step 2: test_data/TD-TC-022359.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022360 |  | PASS | step 1: test_data/TD-TC-022360.step1.auth-only.json; step 2: test_data/TD-TC-022360.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-022361 |  | PASS | test_data/TD-TC-022361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022322 |  | PASS | test_data/TD-TC-022322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022323 |  | PASS | step 1: test_data/TD-TC-022323.step1.auth-only.json; step 2: test_data/TD-TC-022323.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022324 |  | PASS | step 1: test_data/TD-TC-022324.step1.auth-only.json; step 2: test_data/TD-TC-022324.step2.completion.json; step 3: test_data/TD-TC-022324.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022325 |  | PASS | step 1: test_data/TD-TC-022325.step1.auth-only.json; step 2: test_data/TD-TC-022325.step2.completion.json; step 3: test_data/TD-TC-022325.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022326 |  | PASS | step 1: test_data/TD-TC-022326.step1.auth-only.json; step 2: test_data/TD-TC-022326.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022327 |  | PASS | step 1: test_data/TD-TC-022327.step1.auth-only.json; step 2: test_data/TD-TC-022327.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022328 |  | PASS | step 1: test_data/TD-TC-022328.step1.auth-only.json; step 2: test_data/TD-TC-022328.step2.completion.json; step 3: test_data/TD-TC-022328.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022329 |  | PASS | step 1: test_data/TD-TC-022329.step1.auth-only.json; step 2: test_data/TD-TC-022329.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022330 |  | PASS | step 1: test_data/TD-TC-022330.step1.auth-only.json; step 2: test_data/TD-TC-022330.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022342 |  | PASS | test_data/TD-TC-022342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022343 |  | PASS | step 1: test_data/TD-TC-022343.step1.auth-only.json; step 2: test_data/TD-TC-022343.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022344 |  | PASS | step 1: test_data/TD-TC-022344.step1.auth-only.json; step 2: test_data/TD-TC-022344.step2.completion.json; step 3: test_data/TD-TC-022344.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022345 |  | PASS | step 1: test_data/TD-TC-022345.step1.auth-only.json; step 2: test_data/TD-TC-022345.step2.completion.json; step 3: test_data/TD-TC-022345.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022346 |  | PASS | step 1: test_data/TD-TC-022346.step1.auth-only.json; step 2: test_data/TD-TC-022346.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022347 |  | PASS | step 1: test_data/TD-TC-022347.step1.auth-only.json; step 2: test_data/TD-TC-022347.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022348 |  | PASS | step 1: test_data/TD-TC-022348.step1.auth-only.json; step 2: test_data/TD-TC-022348.step2.completion.json; step 3: test_data/TD-TC-022348.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022349 |  | PASS | step 1: test_data/TD-TC-022349.step1.auth-only.json; step 2: test_data/TD-TC-022349.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022350 |  | PASS | step 1: test_data/TD-TC-022350.step1.auth-only.json; step 2: test_data/TD-TC-022350.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL | business_scenario | request | TC-022351 |  | PASS | test_data/TD-TC-022351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022372 |  | PASS | test_data/TD-TC-022372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022373 |  | PASS | step 1: test_data/TD-TC-022373.step1.moto-auth-only.json; step 2: test_data/TD-TC-022373.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022374 |  | PASS | step 1: test_data/TD-TC-022374.step1.moto-auth-only.json; step 2: test_data/TD-TC-022374.step2.completion.json; step 3: test_data/TD-TC-022374.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022375 |  | PASS | step 1: test_data/TD-TC-022375.step1.moto-auth-only.json; step 2: test_data/TD-TC-022375.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022376 |  | PASS | step 1: test_data/TD-TC-022376.step1.moto-auth-only.json; step 2: test_data/TD-TC-022376.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022377 |  | PASS | test_data/TD-TC-022377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022378 |  | PASS | test_data/TD-TC-022378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022379 |  | PASS | test_data/TD-TC-022379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022380 |  | PASS | test_data/TD-TC-022380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022381 |  | PASS | test_data/TD-TC-022381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022382 |  | PASS | test_data/TD-TC-022382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022383 |  | PASS | test_data/TD-TC-022383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-022384 |  | PASS | test_data/TD-TC-022384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022286 |  | PASS | test_data/TD-TC-022286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022287 |  | PASS | step 1: test_data/TD-TC-022287.step1.moto-purchase.json; step 2: test_data/TD-TC-022287.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022288 |  | PASS | step 1: test_data/TD-TC-022288.step1.moto-purchase.json; step 2: test_data/TD-TC-022288.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022289 |  | PASS | step 1: test_data/TD-TC-022289.step1.moto-purchase.json; step 2: test_data/TD-TC-022289.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022290 |  | PASS | step 1: test_data/TD-TC-022290.step1.moto-purchase.json; step 2: test_data/TD-TC-022290.step2.timeout-reversal.json; step 3: test_data/TD-TC-022290.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022291 |  | PASS | step 1: test_data/TD-TC-022291.step1.moto-purchase.json; step 2: test_data/TD-TC-022291.step2.moto-reversal.json; step 3: test_data/TD-TC-022291.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022292 |  | PASS | step 1: test_data/TD-TC-022292.step1.moto-purchase.json; step 2: test_data/TD-TC-022292.step2.timeout-reversal.json; step 3: test_data/TD-TC-022292.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022293 |  | PASS | step 1: test_data/TD-TC-022293.step1.moto-purchase.json; step 2: test_data/TD-TC-022293.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022294 |  | PASS | test_data/TD-TC-022294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-022295 |  | PASS | test_data/TD-TC-022295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022164 |  | PASS | test_data/TD-TC-022164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022166 |  | PASS | test_data/TD-TC-022166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022167 |  | PASS | test_data/TD-TC-022167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022168 |  | PASS | test_data/TD-TC-022168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022170 |  | PASS | test_data/TD-TC-022170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022171 |  | PASS | test_data/TD-TC-022171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022175 |  | PASS | test_data/TD-TC-022175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022176 |  | PASS | test_data/TD-TC-022176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022177 |  | PASS | test_data/TD-TC-022177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022178 |  | PASS | step 1: test_data/TD-TC-022178.step1.purchase.json; step 2: test_data/TD-TC-022178.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022179 |  | PASS | step 1: test_data/TD-TC-022179.step1.purchase.json; step 2: test_data/TD-TC-022179.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022180 |  | PASS | step 1: test_data/TD-TC-022180.step1.purchase.json; step 2: test_data/TD-TC-022180.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022181 |  | PASS | step 1: test_data/TD-TC-022181.step1.purchase.json; step 2: test_data/TD-TC-022181.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022182 |  | PASS | step 1: test_data/TD-TC-022182.step1.purchase.json; step 2: test_data/TD-TC-022182.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022183 |  | PASS | step 1: test_data/TD-TC-022183.step1.purchase.json; step 2: test_data/TD-TC-022183.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022184 |  | PASS | step 1: test_data/TD-TC-022184.step1.purchase.json; step 2: test_data/TD-TC-022184.step2.timeout-reversal.json; step 3: test_data/TD-TC-022184.step3.timeout-reversal.json; step 4: test_data/TD-TC-022184.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022185 |  | PASS | step 1: test_data/TD-TC-022185.step1.purchase.json; step 2: test_data/TD-TC-022185.step2.reversal.json; step 3: test_data/TD-TC-022185.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022186 |  | PASS | step 1: test_data/TD-TC-022186.step1.purchase.json; step 2: test_data/TD-TC-022186.step2.timeout-reversal.json; step 3: test_data/TD-TC-022186.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022187 |  | PASS | step 1: test_data/TD-TC-022187.step1.purchase.json; step 2: test_data/TD-TC-022187.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022190 |  | PASS | test_data/TD-TC-022190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022191 |  | PASS | test_data/TD-TC-022191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022193 |  | PASS | test_data/TD-TC-022193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022255 |  | PASS | test_data/TD-TC-022255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022257 |  | PASS | test_data/TD-TC-022257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022258 |  | PASS | test_data/TD-TC-022258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022259 |  | PASS | test_data/TD-TC-022259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022261 |  | PASS | test_data/TD-TC-022261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022262 |  | PASS | test_data/TD-TC-022262.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022266 |  | PASS | test_data/TD-TC-022266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022267 |  | PASS | test_data/TD-TC-022267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022268 |  | PASS | test_data/TD-TC-022268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022269 |  | PASS | test_data/TD-TC-022269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022270 |  | PASS | step 1: test_data/TD-TC-022270.step1.purchase.json; step 2: test_data/TD-TC-022270.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022271 |  | PASS | step 1: test_data/TD-TC-022271.step1.purchase.json; step 2: test_data/TD-TC-022271.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022272 |  | PASS | step 1: test_data/TD-TC-022272.step1.purchase.json; step 2: test_data/TD-TC-022272.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022273 |  | PASS | step 1: test_data/TD-TC-022273.step1.purchase.json; step 2: test_data/TD-TC-022273.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022274 |  | PASS | step 1: test_data/TD-TC-022274.step1.purchase.json; step 2: test_data/TD-TC-022274.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022275 |  | PASS | step 1: test_data/TD-TC-022275.step1.purchase.json; step 2: test_data/TD-TC-022275.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022276 |  | PASS | step 1: test_data/TD-TC-022276.step1.purchase.json; step 2: test_data/TD-TC-022276.step2.timeout-reversal.json; step 3: test_data/TD-TC-022276.step3.timeout-reversal.json; step 4: test_data/TD-TC-022276.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022277 |  | PASS | step 1: test_data/TD-TC-022277.step1.purchase.json; step 2: test_data/TD-TC-022277.step2.reversal.json; step 3: test_data/TD-TC-022277.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022278 |  | PASS | step 1: test_data/TD-TC-022278.step1.purchase.json; step 2: test_data/TD-TC-022278.step2.timeout-reversal.json; step 3: test_data/TD-TC-022278.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022279 |  | PASS | step 1: test_data/TD-TC-022279.step1.purchase.json; step 2: test_data/TD-TC-022279.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022282 |  | PASS | test_data/TD-TC-022282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022283 |  | PASS | test_data/TD-TC-022283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022285 |  | PASS | test_data/TD-TC-022285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022066 |  | PASS | test_data/TD-TC-022066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022068 |  | PASS | test_data/TD-TC-022068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022069 |  | PASS | test_data/TD-TC-022069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022070 |  | PASS | test_data/TD-TC-022070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022072 |  | PASS | test_data/TD-TC-022072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022073 |  | PASS | test_data/TD-TC-022073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022077 |  | PASS | test_data/TD-TC-022077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022078 |  | PASS | test_data/TD-TC-022078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022079 |  | PASS | test_data/TD-TC-022079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022080 |  | PASS | test_data/TD-TC-022080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022082 |  | PASS | step 1: test_data/TD-TC-022082.step1.purchase.json; step 2: test_data/TD-TC-022082.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022083 |  | PASS | step 1: test_data/TD-TC-022083.step1.purchase.json; step 2: test_data/TD-TC-022083.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022084 |  | PASS | step 1: test_data/TD-TC-022084.step1.purchase.json; step 2: test_data/TD-TC-022084.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022085 |  | PASS | step 1: test_data/TD-TC-022085.step1.purchase.json; step 2: test_data/TD-TC-022085.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022086 |  | PASS | step 1: test_data/TD-TC-022086.step1.purchase.json; step 2: test_data/TD-TC-022086.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022087 |  | PASS | step 1: test_data/TD-TC-022087.step1.purchase.json; step 2: test_data/TD-TC-022087.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022088 |  | PASS | step 1: test_data/TD-TC-022088.step1.purchase.json; step 2: test_data/TD-TC-022088.step2.timeout-reversal.json; step 3: test_data/TD-TC-022088.step3.timeout-reversal.json; step 4: test_data/TD-TC-022088.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022089 |  | PASS | step 1: test_data/TD-TC-022089.step1.purchase.json; step 2: test_data/TD-TC-022089.step2.reversal.json; step 3: test_data/TD-TC-022089.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022090 |  | PASS | step 1: test_data/TD-TC-022090.step1.purchase.json; step 2: test_data/TD-TC-022090.step2.timeout-reversal.json; step 3: test_data/TD-TC-022090.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022091 |  | PASS | step 1: test_data/TD-TC-022091.step1.purchase.json; step 2: test_data/TD-TC-022091.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022095 |  | PASS | test_data/TD-TC-022095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022097 |  | PASS | test_data/TD-TC-022097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-022443 |  | PASS | test_data/TD-TC-022443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-022445 |  | PASS | test_data/TD-TC-022445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022098 |  | PASS | test_data/TD-TC-022098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022100 |  | PASS | test_data/TD-TC-022100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022101 |  | PASS | test_data/TD-TC-022101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022102 |  | PASS | test_data/TD-TC-022102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022104 |  | PASS | test_data/TD-TC-022104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022105 |  | PASS | test_data/TD-TC-022105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022109 |  | PASS | test_data/TD-TC-022109.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022110 |  | PASS | test_data/TD-TC-022110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022111 |  | PASS | test_data/TD-TC-022111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022113 |  | PASS | step 1: test_data/TD-TC-022113.step1.purchase.json; step 2: test_data/TD-TC-022113.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022114 |  | PASS | step 1: test_data/TD-TC-022114.step1.purchase.json; step 2: test_data/TD-TC-022114.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022115 |  | PASS | step 1: test_data/TD-TC-022115.step1.purchase.json; step 2: test_data/TD-TC-022115.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022116 |  | PASS | step 1: test_data/TD-TC-022116.step1.purchase.json; step 2: test_data/TD-TC-022116.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022117 |  | PASS | step 1: test_data/TD-TC-022117.step1.purchase.json; step 2: test_data/TD-TC-022117.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022118 |  | PASS | step 1: test_data/TD-TC-022118.step1.purchase.json; step 2: test_data/TD-TC-022118.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022119 |  | PASS | step 1: test_data/TD-TC-022119.step1.purchase.json; step 2: test_data/TD-TC-022119.step2.timeout-reversal.json; step 3: test_data/TD-TC-022119.step3.timeout-reversal.json; step 4: test_data/TD-TC-022119.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022120 |  | PASS | step 1: test_data/TD-TC-022120.step1.purchase.json; step 2: test_data/TD-TC-022120.step2.reversal.json; step 3: test_data/TD-TC-022120.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022121 |  | PASS | step 1: test_data/TD-TC-022121.step1.purchase.json; step 2: test_data/TD-TC-022121.step2.timeout-reversal.json; step 3: test_data/TD-TC-022121.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022122 |  | PASS | step 1: test_data/TD-TC-022122.step1.purchase.json; step 2: test_data/TD-TC-022122.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022126 |  | PASS | test_data/TD-TC-022126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022128 |  | PASS | test_data/TD-TC-022128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-022442 |  | PASS | test_data/TD-TC-022442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022225 |  | PASS | test_data/TD-TC-022225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022227 |  | PASS | test_data/TD-TC-022227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022228 |  | PASS | test_data/TD-TC-022228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022229 |  | PASS | test_data/TD-TC-022229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022231 |  | PASS | test_data/TD-TC-022231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022232 |  | PASS | test_data/TD-TC-022232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022236 |  | PASS | test_data/TD-TC-022236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022237 |  | PASS | test_data/TD-TC-022237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022238 |  | PASS | test_data/TD-TC-022238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022239 |  | PASS | step 1: test_data/TD-TC-022239.step1.purchase.json; step 2: test_data/TD-TC-022239.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022240 |  | PASS | step 1: test_data/TD-TC-022240.step1.purchase.json; step 2: test_data/TD-TC-022240.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022241 |  | PASS | step 1: test_data/TD-TC-022241.step1.purchase.json; step 2: test_data/TD-TC-022241.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022242 |  | PASS | step 1: test_data/TD-TC-022242.step1.purchase.json; step 2: test_data/TD-TC-022242.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022243 |  | PASS | step 1: test_data/TD-TC-022243.step1.purchase.json; step 2: test_data/TD-TC-022243.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022244 |  | PASS | step 1: test_data/TD-TC-022244.step1.purchase.json; step 2: test_data/TD-TC-022244.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022245 |  | PASS | step 1: test_data/TD-TC-022245.step1.purchase.json; step 2: test_data/TD-TC-022245.step2.timeout-reversal.json; step 3: test_data/TD-TC-022245.step3.timeout-reversal.json; step 4: test_data/TD-TC-022245.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022246 |  | PASS | step 1: test_data/TD-TC-022246.step1.purchase.json; step 2: test_data/TD-TC-022246.step2.reversal.json; step 3: test_data/TD-TC-022246.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022247 |  | PASS | step 1: test_data/TD-TC-022247.step1.purchase.json; step 2: test_data/TD-TC-022247.step2.timeout-reversal.json; step 3: test_data/TD-TC-022247.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022248 |  | PASS | step 1: test_data/TD-TC-022248.step1.purchase.json; step 2: test_data/TD-TC-022248.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022251 |  | PASS | test_data/TD-TC-022251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022252 |  | PASS | test_data/TD-TC-022252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-022254 |  | PASS | test_data/TD-TC-022254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022129 |  | PASS | test_data/TD-TC-022129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022131 |  | PASS | test_data/TD-TC-022131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022132 |  | PASS | test_data/TD-TC-022132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022133 |  | PASS | test_data/TD-TC-022133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022135 |  | PASS | test_data/TD-TC-022135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022136 |  | PASS | test_data/TD-TC-022136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022140 |  | PASS | test_data/TD-TC-022140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022141 |  | PASS | test_data/TD-TC-022141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022142 |  | PASS | test_data/TD-TC-022142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022143 |  | PASS | test_data/TD-TC-022143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022144 |  | PASS | test_data/TD-TC-022144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022145 |  | PASS | test_data/TD-TC-022145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022146 |  | PASS | step 1: test_data/TD-TC-022146.step1.purchase.json; step 2: test_data/TD-TC-022146.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022147 |  | PASS | step 1: test_data/TD-TC-022147.step1.purchase.json; step 2: test_data/TD-TC-022147.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022148 |  | PASS | step 1: test_data/TD-TC-022148.step1.purchase.json; step 2: test_data/TD-TC-022148.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022149 |  | PASS | step 1: test_data/TD-TC-022149.step1.purchase.json; step 2: test_data/TD-TC-022149.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022150 |  | PASS | step 1: test_data/TD-TC-022150.step1.purchase.json; step 2: test_data/TD-TC-022150.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022151 |  | PASS | step 1: test_data/TD-TC-022151.step1.purchase.json; step 2: test_data/TD-TC-022151.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022152 |  | PASS | step 1: test_data/TD-TC-022152.step1.purchase.json; step 2: test_data/TD-TC-022152.step2.timeout-reversal.json; step 3: test_data/TD-TC-022152.step3.timeout-reversal.json; step 4: test_data/TD-TC-022152.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022153 |  | PASS | step 1: test_data/TD-TC-022153.step1.purchase.json; step 2: test_data/TD-TC-022153.step2.reversal.json; step 3: test_data/TD-TC-022153.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022154 |  | PASS | step 1: test_data/TD-TC-022154.step1.purchase.json; step 2: test_data/TD-TC-022154.step2.timeout-reversal.json; step 3: test_data/TD-TC-022154.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022155 |  | PASS | step 1: test_data/TD-TC-022155.step1.purchase.json; step 2: test_data/TD-TC-022155.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022159 |  | PASS | test_data/TD-TC-022159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022161 |  | PASS | test_data/TD-TC-022161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022162 |  | PASS | test_data/TD-TC-022162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022163 |  | PASS | test_data/TD-TC-022163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022194 |  | PASS | test_data/TD-TC-022194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022196 |  | PASS | test_data/TD-TC-022196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022197 |  | PASS | test_data/TD-TC-022197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022198 |  | PASS | test_data/TD-TC-022198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022200 |  | PASS | test_data/TD-TC-022200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022201 |  | PASS | test_data/TD-TC-022201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022205 |  | PASS | test_data/TD-TC-022205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022206 |  | PASS | test_data/TD-TC-022206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022207 |  | PASS | test_data/TD-TC-022207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022208 |  | PASS | test_data/TD-TC-022208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022209 |  | PASS | step 1: test_data/TD-TC-022209.step1.purchase.json; step 2: test_data/TD-TC-022209.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022210 |  | PASS | step 1: test_data/TD-TC-022210.step1.purchase.json; step 2: test_data/TD-TC-022210.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022211 |  | PASS | step 1: test_data/TD-TC-022211.step1.purchase.json; step 2: test_data/TD-TC-022211.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022212 |  | PASS | step 1: test_data/TD-TC-022212.step1.purchase.json; step 2: test_data/TD-TC-022212.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022213 |  | PASS | step 1: test_data/TD-TC-022213.step1.purchase.json; step 2: test_data/TD-TC-022213.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022214 |  | PASS | step 1: test_data/TD-TC-022214.step1.purchase.json; step 2: test_data/TD-TC-022214.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022215 |  | PASS | step 1: test_data/TD-TC-022215.step1.purchase.json; step 2: test_data/TD-TC-022215.step2.timeout-reversal.json; step 3: test_data/TD-TC-022215.step3.timeout-reversal.json; step 4: test_data/TD-TC-022215.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022216 |  | PASS | step 1: test_data/TD-TC-022216.step1.purchase.json; step 2: test_data/TD-TC-022216.step2.reversal.json; step 3: test_data/TD-TC-022216.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022217 |  | PASS | step 1: test_data/TD-TC-022217.step1.purchase.json; step 2: test_data/TD-TC-022217.step2.timeout-reversal.json; step 3: test_data/TD-TC-022217.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022218 |  | PASS | step 1: test_data/TD-TC-022218.step1.purchase.json; step 2: test_data/TD-TC-022218.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022221 |  | PASS | test_data/TD-TC-022221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022222 |  | PASS | test_data/TD-TC-022222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL | business_scenario | request | TC-022224 |  | PASS | test_data/TD-TC-022224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022402 |  | PASS | test_data/TD-TC-022402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022403 |  | PASS | step 1: test_data/TD-TC-022403.step1.return.json; step 2: test_data/TD-TC-022403.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022404 |  | PASS | step 1: test_data/TD-TC-022404.step1.return.json; step 2: test_data/TD-TC-022404.step2.void-return.json; step 3: test_data/TD-TC-022404.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022405 |  | PASS | step 1: test_data/TD-TC-022405.step1.return.json; step 2: test_data/TD-TC-022405.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022406 |  | PASS | test_data/TD-TC-022406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022417 |  | PASS | test_data/TD-TC-022417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022418 |  | PASS | step 1: test_data/TD-TC-022418.step1.return.json; step 2: test_data/TD-TC-022418.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022419 |  | PASS | step 1: test_data/TD-TC-022419.step1.return.json; step 2: test_data/TD-TC-022419.step2.void-return.json; step 3: test_data/TD-TC-022419.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022420 |  | PASS | step 1: test_data/TD-TC-022420.step1.return.json; step 2: test_data/TD-TC-022420.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-022421 |  | PASS | test_data/TD-TC-022421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022385 |  | PASS | test_data/TD-TC-022385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022386 |  | PASS | step 1: test_data/TD-TC-022386.step1.return.json; step 2: test_data/TD-TC-022386.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022387 |  | PASS | step 1: test_data/TD-TC-022387.step1.return.json; step 2: test_data/TD-TC-022387.step2.void-return.json; step 3: test_data/TD-TC-022387.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022388 |  | PASS | step 1: test_data/TD-TC-022388.step1.return.json; step 2: test_data/TD-TC-022388.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022389 |  | PASS | test_data/TD-TC-022389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022440 |  | PASS | test_data/TD-TC-022440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022441 |  | PASS | test_data/TD-TC-022441.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT | business_scenario | request | TC-022444 |  | PASS | test_data/TD-TC-022444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-022391 |  | PASS | test_data/TD-TC-022391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-022392 |  | PASS | step 1: test_data/TD-TC-022392.step1.return.json; step 2: test_data/TD-TC-022392.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-022393 |  | PASS | step 1: test_data/TD-TC-022393.step1.return.json; step 2: test_data/TD-TC-022393.step2.void-return.json; step 3: test_data/TD-TC-022393.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-022394 |  | PASS | step 1: test_data/TD-TC-022394.step1.return.json; step 2: test_data/TD-TC-022394.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-022395 |  | PASS | test_data/TD-TC-022395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK | business_scenario | request | TC-022412 |  | PASS | test_data/TD-TC-022412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK | business_scenario | request | TC-022413 |  | PASS | step 1: test_data/TD-TC-022413.step1.return.json; step 2: test_data/TD-TC-022413.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK | business_scenario | request | TC-022414 |  | PASS | step 1: test_data/TD-TC-022414.step1.return.json; step 2: test_data/TD-TC-022414.step2.void-return.json; step 3: test_data/TD-TC-022414.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK | business_scenario | request | TC-022415 |  | PASS | step 1: test_data/TD-TC-022415.step1.return.json; step 2: test_data/TD-TC-022415.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK | business_scenario | request | TC-022416 |  | PASS | test_data/TD-TC-022416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE | business_scenario | request | TC-022397 |  | PASS | test_data/TD-TC-022397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE | business_scenario | request | TC-022398 |  | PASS | step 1: test_data/TD-TC-022398.step1.return.json; step 2: test_data/TD-TC-022398.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE | business_scenario | request | TC-022399 |  | PASS | step 1: test_data/TD-TC-022399.step1.return.json; step 2: test_data/TD-TC-022399.step2.void-return.json; step 3: test_data/TD-TC-022399.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE | business_scenario | request | TC-022400 |  | PASS | step 1: test_data/TD-TC-022400.step1.return.json; step 2: test_data/TD-TC-022400.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL | business_scenario | request | TC-022407 |  | PASS | test_data/TD-TC-022407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL | business_scenario | request | TC-022408 |  | PASS | step 1: test_data/TD-TC-022408.step1.return.json; step 2: test_data/TD-TC-022408.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL | business_scenario | request | TC-022409 |  | PASS | step 1: test_data/TD-TC-022409.step1.return.json; step 2: test_data/TD-TC-022409.step2.void-return.json; step 3: test_data/TD-TC-022409.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL | business_scenario | request | TC-022410 |  | PASS | step 1: test_data/TD-TC-022410.step1.return.json; step 2: test_data/TD-TC-022410.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL | business_scenario | request | TC-022411 |  | PASS | test_data/TD-TC-022411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F5135792 | BUYPASS ATL105 Sinclair Proprietary | TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F5135792 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Sinclair Proprietary
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022427** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe — TC-022427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022427.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022428** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe — TC-022428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022428.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-022428.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022428.step2.totals.json`
  - **TC-022429** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe — TC-022429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022429.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022436** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device — TC-022436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022436.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022437** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device — TC-022437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022437.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-022437.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022437.step2.totals.json`
  - **TC-022438** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device — TC-022438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022438.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022433** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback — TC-022433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022433.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022434** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback — TC-022434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022434.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-022434.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022434.step2.totals.json`
  - **TC-022435** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback — TC-022435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022435.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022422** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe — TC-022422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022422.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022423** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe — TC-022423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022423.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-022423.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022423.step2.totals.json`
  - **TC-022424** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe — TC-022424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022424.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022425** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe — TC-022425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022425.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022426** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe — TC-022426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022426.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022430** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed — TC-022430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022430.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-022431** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed — TC-022431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022431.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-022431.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022431.step2.totals.json`
  - **TC-022432** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed — TC-022432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022432.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A084` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022332** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022332.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022333** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022333.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022333.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022333.step2.completion.json`
  - **TC-022334** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022334.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022334.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022334.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022334.step3.reversal.json`
  - **TC-022335** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022335.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022335.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022335.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022335.step3.timeout-reversal.json`
  - **TC-022336** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022336.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022336.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022336.step2.completion.json`
  - **TC-022337** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022337.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022337.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022337.step2.completion.json`
  - **TC-022338** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022338.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022338.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022338.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022338.step3.totals.json`
  - **TC-022339** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022339.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022339.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022339.step2.totals.json`
  - **TC-022340** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022340.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022340.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022340.step2.completion.json`
  - **TC-022341** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe — TC-022341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022341.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022362** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022362.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022363** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022363.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022363.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022363.step2.completion.json`
  - **TC-022364** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022364.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022364.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022364.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022364.step3.reversal.json`
  - **TC-022365** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022365.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022365.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022365.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022365.step3.timeout-reversal.json`
  - **TC-022366** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022366.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022366.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022366.step2.completion.json`
  - **TC-022367** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022367.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022367.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022367.step2.completion.json`
  - **TC-022368** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022368.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022368.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022368.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022368.step3.totals.json`
  - **TC-022369** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022369.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022369.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022369.step2.totals.json`
  - **TC-022370** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022370.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022370.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022370.step2.completion.json`
  - **TC-022371** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-022371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022371.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022296** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022296.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022297** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022297.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022297.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022297.step2.completion.json`
  - **TC-022298** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022298.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022298.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022298.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022298.step3.reversal.json`
  - **TC-022299** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022299.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022299.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022299.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022299.step3.timeout-reversal.json`
  - **TC-022300** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022300.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022300.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022300.step2.completion.json`
  - **TC-022301** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022301.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022301.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022301.step2.completion.json`
  - **TC-022302** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022302.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022302.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022302.step2.completion.json`
  - **TC-022303** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022303.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022303.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022303.step2.completion.json`
  - **TC-022304** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022304.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022304.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022304.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022304.step3.totals.json`
  - **TC-022305** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022305.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022305.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022305.step2.totals.json`
  - **TC-022306** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022306.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022307** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip — TC-022307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022307.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022307.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022307.step2.completion.json`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022309** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022309.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022310** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022310.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022310.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022310.step2.completion.json`
  - **TC-022311** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022311.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022311.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022311.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022311.step3.reversal.json`
  - **TC-022312** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022312.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022312.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022312.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022312.step3.timeout-reversal.json`
  - **TC-022313** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022313.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022313.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022313.step2.completion.json`
  - **TC-022314** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022314.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022314.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022314.step2.completion.json`
  - **TC-022315** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022315.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022315.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022315.step2.completion.json`
  - **TC-022316** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022316.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022316.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022316.step2.completion.json`
  - **TC-022317** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022317.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022317.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022317.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022317.step3.totals.json`
  - **TC-022318** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022318.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022318.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022318.step2.totals.json`
  - **TC-022319** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022319.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022320** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip — TC-022320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022320.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022320.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022320.step2.completion.json`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022352** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022352.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022353** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022353.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022353.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022353.step2.completion.json`
  - **TC-022354** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022354.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022354.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022354.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022354.step3.reversal.json`
  - **TC-022355** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022355.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022355.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022355.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022355.step3.timeout-reversal.json`
  - **TC-022356** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022356.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022356.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022356.step2.completion.json`
  - **TC-022357** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022357.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022357.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022357.step2.completion.json`
  - **TC-022358** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022358.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022358.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022358.step3.totals.json`
  - **TC-022359** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022359.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022359.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022359.step2.totals.json`
  - **TC-022360** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022360.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022360.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022360.step2.completion.json`
  - **TC-022361** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback — TC-022361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022361.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022322** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022322.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022323** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022323.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022323.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022323.step2.completion.json`
  - **TC-022324** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022324.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022324.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022324.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022324.step3.reversal.json`
  - **TC-022325** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022325.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022325.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022325.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022325.step3.timeout-reversal.json`
  - **TC-022326** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022326.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022326.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022326.step2.completion.json`
  - **TC-022327** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022327.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022327.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022327.step2.completion.json`
  - **TC-022328** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022328.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022328.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022328.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022328.step3.totals.json`
  - **TC-022329** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022329.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022329.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022329.step2.totals.json`
  - **TC-022330** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe — TC-022330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022330.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022330.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022330.step2.completion.json`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022342** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022342.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022343** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022343.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022343.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022343.step2.completion.json`
  - **TC-022344** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022344.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022344.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022344.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022344.step3.reversal.json`
  - **TC-022345** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022345.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022345.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022345.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022345.step3.timeout-reversal.json`
  - **TC-022346** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022346.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022346.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022346.step2.completion.json`
  - **TC-022347** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022347.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022347.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022347.step2.completion.json`
  - **TC-022348** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022348.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022348.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022348.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022348.step3.totals.json`
  - **TC-022349** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022349.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022349.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022349.step2.totals.json`
  - **TC-022350** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022350.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022350.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022350.step2.completion.json`
  - **TC-022351** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed — TC-022351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022351.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022372** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022372.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022373** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022373.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-022373.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-022373.step2.completion.json`
  - **TC-022374** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022374.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-022374.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-022374.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022374.step3.totals.json`
  - **TC-022375** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022375.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-022375.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022375.step2.totals.json`
  - **TC-022376** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022376.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-022376.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-022376.step2.completion.json`
  - **TC-022377** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022378** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022378.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022379** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022379.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022380** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022380.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022381** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022381.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022382** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022382.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022383** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022383.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022384** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-022384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022384.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022286** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022286.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022287** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022287.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022287.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-022287.step2.moto-reversal.json`
  - **TC-022288** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022288.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022288.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022288.step2.timeout-reversal.json`
  - **TC-022289** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022289.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022289.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022289.step2.timeout-reversal.json`
  - **TC-022290** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022290.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022290.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022290.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022290.step3.moto-purchase.json`
  - **TC-022291** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022291.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022291.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-022291.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022291.step3.totals.json`
  - **TC-022292** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022292.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022292.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022292.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022292.step3.totals.json`
  - **TC-022293** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022293.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-022293.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022293.step2.totals.json`
  - **TC-022294** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022294.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022295** — BUYPASS ATL105 Sinclair Proprietary Mail/Phone Purchase – Manual / Keyed — TC-022295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022295.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022164** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022164.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022166** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022166.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022167** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022167.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022168** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022168.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022170** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022170.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022171** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022171.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022175** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022175.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022176** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022176.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022177** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022177.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022178** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022178.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022178.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022178.step2.reversal.json`
  - **TC-022179** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022179.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022179.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022179.step2.timeout-reversal.json`
  - **TC-022180** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022180.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022180.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022180.step2.void.json`
  - **TC-022181** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022181.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022181.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022181.step2.timeout-reversal.json`
  - **TC-022182** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022182.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022182.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022182.step2.split-tender.json`
  - **TC-022183** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022183.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022183.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022183.step2.timeout-reversal.json`
  - **TC-022184** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022184.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022184.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022184.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022184.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022184.step4.timeout-reversal.json`
  - **TC-022185** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022185.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022185.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022185.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022185.step3.totals.json`
  - **TC-022186** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022186.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022186.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022186.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022186.step3.totals.json`
  - **TC-022187** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022187.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022187.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022187.step2.totals.json`
  - **TC-022190** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022190.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022191** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022191.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022193** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-022193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022193.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022255** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022255.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022257** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022257.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022258** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022258.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022259** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022259.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022261** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022261.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022262** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022262.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022266** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022266.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022267** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022267.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022268** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022268.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022269** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022269.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022270** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022270.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022270.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022270.step2.reversal.json`
  - **TC-022271** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022271.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022271.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022271.step2.timeout-reversal.json`
  - **TC-022272** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022272.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022272.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022272.step2.void.json`
  - **TC-022273** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022273.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022273.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022273.step2.timeout-reversal.json`
  - **TC-022274** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022274.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022274.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022274.step2.split-tender.json`
  - **TC-022275** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022275.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022275.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022275.step2.timeout-reversal.json`
  - **TC-022276** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022276.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022276.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022276.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022276.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022276.step4.timeout-reversal.json`
  - **TC-022277** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022277.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022277.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022277.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022277.step3.totals.json`
  - **TC-022278** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022278.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022278.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022278.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022278.step3.totals.json`
  - **TC-022279** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022279.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022279.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022279.step2.totals.json`
  - **TC-022282** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022282.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022283** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022283.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022285** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-022285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022285.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022066** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022066.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022068** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022068.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022069** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022069.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022070** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022070.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022072** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022072.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022073** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022073.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022077** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022077.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022078** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022078.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022079** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022079.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022080** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022080.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022082** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022082.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022082.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022082.step2.reversal.json`
  - **TC-022083** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022083.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022083.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022083.step2.timeout-reversal.json`
  - **TC-022084** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022084.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022084.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022084.step2.void.json`
  - **TC-022085** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022085.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022085.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022085.step2.timeout-reversal.json`
  - **TC-022086** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022086.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022086.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022086.step2.split-tender.json`
  - **TC-022087** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022087.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022087.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022087.step2.timeout-reversal.json`
  - **TC-022088** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022088.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022088.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022088.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022088.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022088.step4.timeout-reversal.json`
  - **TC-022089** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022089.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022089.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022089.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022089.step3.totals.json`
  - **TC-022090** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022090.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022090.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022090.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022090.step3.totals.json`
  - **TC-022091** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022091.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022091.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022091.step2.totals.json`
  - **TC-022095** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022095.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022097** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022097.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022443** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022443.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022445** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip — TC-022445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022445.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022098** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022098.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022100** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022100.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022101** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022101.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022102** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022102.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022104** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022104.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022105** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022105.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022109** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022109.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022110** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022110.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022111** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022111.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022113** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022113.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022113.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022113.step2.reversal.json`
  - **TC-022114** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022114.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022114.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022114.step2.timeout-reversal.json`
  - **TC-022115** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022115.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022115.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022115.step2.void.json`
  - **TC-022116** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022116.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022116.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022116.step2.timeout-reversal.json`
  - **TC-022117** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022117.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022117.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022117.step2.split-tender.json`
  - **TC-022118** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022118.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022118.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022118.step2.timeout-reversal.json`
  - **TC-022119** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022119.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022119.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022119.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022119.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022119.step4.timeout-reversal.json`
  - **TC-022120** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022120.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022120.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022120.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022120.step3.totals.json`
  - **TC-022121** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022121.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022121.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022121.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022121.step3.totals.json`
  - **TC-022122** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022122.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022122.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022122.step2.totals.json`
  - **TC-022126** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022126.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022128** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022128.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022442** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip — TC-022442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022442.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022225** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022225.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022227** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022227.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022228** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022228.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022229** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022229.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022231** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022231.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022232** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022232.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022236** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022236.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022237** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022237.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022238** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022238.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022239** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022239.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022239.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022239.step2.reversal.json`
  - **TC-022240** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022240.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022240.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022240.step2.timeout-reversal.json`
  - **TC-022241** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022241.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022241.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022241.step2.void.json`
  - **TC-022242** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022242.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022242.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022242.step2.timeout-reversal.json`
  - **TC-022243** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022243.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022243.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022243.step2.split-tender.json`
  - **TC-022244** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022244.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022244.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022244.step2.timeout-reversal.json`
  - **TC-022245** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022245.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022245.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022245.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022245.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022245.step4.timeout-reversal.json`
  - **TC-022246** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022246.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022246.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022246.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022246.step3.totals.json`
  - **TC-022247** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022247.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022247.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022247.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022247.step3.totals.json`
  - **TC-022248** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022248.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022248.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022248.step2.totals.json`
  - **TC-022251** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022251.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022252** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022252.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022254** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback — TC-022254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022254.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022129** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022129.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022131** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022131.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022132** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022132.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022133** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022133.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022135** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022135.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022136** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022136.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022140** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022140.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022141** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022141.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022142** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022142.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022143** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022143.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022144** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022144.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022145** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022145.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022146** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022146.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022146.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022146.step2.reversal.json`
  - **TC-022147** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022147.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022147.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022147.step2.timeout-reversal.json`
  - **TC-022148** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022148.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022148.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022148.step2.void.json`
  - **TC-022149** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022149.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022149.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022149.step2.timeout-reversal.json`
  - **TC-022150** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022150.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022150.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022150.step2.split-tender.json`
  - **TC-022151** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022151.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022151.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022151.step2.timeout-reversal.json`
  - **TC-022152** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022152.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022152.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022152.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022152.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022152.step4.timeout-reversal.json`
  - **TC-022153** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022153.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022153.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022153.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022153.step3.totals.json`
  - **TC-022154** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022154.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022154.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022154.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022154.step3.totals.json`
  - **TC-022155** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022155.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022155.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022155.step2.totals.json`
  - **TC-022159** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022159.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022161** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022161.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022162** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022163** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe — TC-022163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022163.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022194** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022194.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022196** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022196.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022197** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022197.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022198** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022198.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022200** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022200.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022201** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022201.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022205** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022205.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022206** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022206.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022207** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022207.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022208** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022208.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022209** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022209.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022209.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022209.step2.reversal.json`
  - **TC-022210** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022210.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022210.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022210.step2.timeout-reversal.json`
  - **TC-022211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022211.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022211.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022211.step2.void.json`
  - **TC-022212** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022212.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022212.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022212.step2.timeout-reversal.json`
  - **TC-022213** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022213.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022213.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022213.step2.split-tender.json`
  - **TC-022214** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022214.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022214.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022214.step2.timeout-reversal.json`
  - **TC-022215** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022215.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022215.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022215.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022215.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022215.step4.timeout-reversal.json`
  - **TC-022216** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022216.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022216.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022216.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022216.step3.totals.json`
  - **TC-022217** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022217.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022217.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022217.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022217.step3.totals.json`
  - **TC-022218** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022218.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022218.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022218.step2.totals.json`
  - **TC-022221** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022221.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022222** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022222.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022224** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed — TC-022224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022224.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022402** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-022402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022402.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022403** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-022403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022403.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022403.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022403.step2.void-return.json`
  - **TC-022404** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-022404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022404.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022404.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022404.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022404.step3.totals.json`
  - **TC-022405** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-022405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022405.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022405.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022405.step2.totals.json`
  - **TC-022406** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-022406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022406.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022417** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-022417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022417.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022418** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-022418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022418.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022418.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022418.step2.void-return.json`
  - **TC-022419** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-022419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022419.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022419.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022419.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022419.step3.totals.json`
  - **TC-022420** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-022420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022420.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022420.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022420.step2.totals.json`
  - **TC-022421** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-022421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022421.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022385** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022385.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022386** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022386.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022386.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022386.step2.void-return.json`
  - **TC-022387** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022387.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022387.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022387.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022387.step3.totals.json`
  - **TC-022388** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022388.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022388.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022388.step2.totals.json`
  - **TC-022389** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022389.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022440** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022440.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-022441** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022441.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-022444** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip — TC-022444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022444.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022391** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip — TC-022391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022391.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022392** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip — TC-022392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022392.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022392.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022392.step2.void-return.json`
  - **TC-022393** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip — TC-022393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022393.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022393.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022393.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022393.step3.totals.json`
  - **TC-022394** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip — TC-022394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022394.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022394.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022394.step2.totals.json`
  - **TC-022395** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip — TC-022395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022395.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022412** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback — TC-022412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022412.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022413** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback — TC-022413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022413.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022413.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022413.step2.void-return.json`
  - **TC-022414** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback — TC-022414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022414.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022414.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022414.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022414.step3.totals.json`
  - **TC-022415** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback — TC-022415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022415.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022415.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022415.step2.totals.json`
  - **TC-022416** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback — TC-022416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022416.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022397** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe — TC-022397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022397.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022398** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe — TC-022398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022398.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022398.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022398.step2.void-return.json`
  - **TC-022399** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe — TC-022399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022399.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022399.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022399.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022399.step3.totals.json`
  - **TC-022400** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe — TC-022400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022400.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022400.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022400.step2.totals.json`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022407** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed — TC-022407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022407.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022408** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed — TC-022408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022408.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022408.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022408.step2.void-return.json`
  - **TC-022409** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed — TC-022409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022409.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022409.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022409.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022409.step3.totals.json`
  - **TC-022410** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed — TC-022410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022410.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022410.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022410.step2.totals.json`
  - **TC-022411** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed — TC-022411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022411.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7084` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-SINCLAIR-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Sinclair Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
