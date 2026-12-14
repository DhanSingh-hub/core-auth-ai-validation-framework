# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-0afa4d9656` · Filter `full-atl105` · Selection `{"network": ["PAYPOINT"], "platform": ["BUYPASS"], "program": ["STORED_VALUE"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:19:03.936873+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:19:05.342002+00:00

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
| Total scenarios / test cases | 212 / 228 |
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
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015377 |  | PASS | test_data/TD-TC-015377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015379 |  | PASS | test_data/TD-TC-015379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015380 |  | PASS | test_data/TD-TC-015380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015381 |  | PASS | test_data/TD-TC-015381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015383 |  | PASS | test_data/TD-TC-015383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015384 |  | PASS | test_data/TD-TC-015384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015388 |  | PASS | test_data/TD-TC-015388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015389 |  | PASS | test_data/TD-TC-015389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015390 |  | PASS | test_data/TD-TC-015390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015391 |  | PASS | step 1: test_data/TD-TC-015391.step1.auth-only.json; step 2: test_data/TD-TC-015391.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015392 |  | PASS | step 1: test_data/TD-TC-015392.step1.auth-only.json; step 2: test_data/TD-TC-015392.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015393 |  | PASS | step 1: test_data/TD-TC-015393.step1.auth-only.json; step 2: test_data/TD-TC-015393.step2.completion.json; step 3: test_data/TD-TC-015393.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015394 |  | PASS | step 1: test_data/TD-TC-015394.step1.auth-only.json; step 2: test_data/TD-TC-015394.step2.completion.json; step 3: test_data/TD-TC-015394.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015395 |  | PASS | step 1: test_data/TD-TC-015395.step1.auth-only.json; step 2: test_data/TD-TC-015395.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015396 |  | PASS | step 1: test_data/TD-TC-015396.step1.auth-only.json; step 2: test_data/TD-TC-015396.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015397 |  | PASS | step 1: test_data/TD-TC-015397.step1.auth-only.json; step 2: test_data/TD-TC-015397.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015398 |  | PASS | step 1: test_data/TD-TC-015398.step1.auth-only.json; step 2: test_data/TD-TC-015398.step2.cancellation.json; step 3: test_data/TD-TC-015398.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015399 |  | PASS | step 1: test_data/TD-TC-015399.step1.auth-only.json; step 2: test_data/TD-TC-015399.step2.cancellation.json; step 3: test_data/TD-TC-015399.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015400 |  | PASS | step 1: test_data/TD-TC-015400.step1.auth-only.json; step 2: test_data/TD-TC-015400.step2.completion.json; step 3: test_data/TD-TC-015400.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015401 |  | PASS | step 1: test_data/TD-TC-015401.step1.auth-only.json; step 2: test_data/TD-TC-015401.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015403 |  | PASS | step 1: test_data/TD-TC-015403.step1.auth-only.json; step 2: test_data/TD-TC-015403.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015404 |  | PASS | test_data/TD-TC-015404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015405 |  | PASS | test_data/TD-TC-015405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015407 |  | PASS | test_data/TD-TC-015407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015440 |  | PASS | test_data/TD-TC-015440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015442 |  | PASS | test_data/TD-TC-015442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015443 |  | PASS | test_data/TD-TC-015443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015444 |  | PASS | test_data/TD-TC-015444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015446 |  | PASS | test_data/TD-TC-015446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015447 |  | PASS | test_data/TD-TC-015447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015451 |  | PASS | test_data/TD-TC-015451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015452 |  | PASS | test_data/TD-TC-015452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015453 |  | PASS | test_data/TD-TC-015453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015454 |  | PASS | test_data/TD-TC-015454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015455 |  | PASS | step 1: test_data/TD-TC-015455.step1.auth-only.json; step 2: test_data/TD-TC-015455.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015456 |  | PASS | step 1: test_data/TD-TC-015456.step1.auth-only.json; step 2: test_data/TD-TC-015456.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015457 |  | PASS | step 1: test_data/TD-TC-015457.step1.auth-only.json; step 2: test_data/TD-TC-015457.step2.completion.json; step 3: test_data/TD-TC-015457.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015458 |  | PASS | step 1: test_data/TD-TC-015458.step1.auth-only.json; step 2: test_data/TD-TC-015458.step2.completion.json; step 3: test_data/TD-TC-015458.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015459 |  | PASS | step 1: test_data/TD-TC-015459.step1.auth-only.json; step 2: test_data/TD-TC-015459.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015460 |  | PASS | step 1: test_data/TD-TC-015460.step1.auth-only.json; step 2: test_data/TD-TC-015460.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015461 |  | PASS | step 1: test_data/TD-TC-015461.step1.auth-only.json; step 2: test_data/TD-TC-015461.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015462 |  | PASS | step 1: test_data/TD-TC-015462.step1.auth-only.json; step 2: test_data/TD-TC-015462.step2.cancellation.json; step 3: test_data/TD-TC-015462.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015463 |  | PASS | step 1: test_data/TD-TC-015463.step1.auth-only.json; step 2: test_data/TD-TC-015463.step2.cancellation.json; step 3: test_data/TD-TC-015463.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015464 |  | PASS | step 1: test_data/TD-TC-015464.step1.auth-only.json; step 2: test_data/TD-TC-015464.step2.completion.json; step 3: test_data/TD-TC-015464.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015465 |  | PASS | step 1: test_data/TD-TC-015465.step1.auth-only.json; step 2: test_data/TD-TC-015465.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015467 |  | PASS | step 1: test_data/TD-TC-015467.step1.auth-only.json; step 2: test_data/TD-TC-015467.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015468 |  | PASS | test_data/TD-TC-015468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015469 |  | PASS | test_data/TD-TC-015469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015471 |  | PASS | test_data/TD-TC-015471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-015557 |  | PASS | test_data/TD-TC-015557.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015340 |  | PASS | test_data/TD-TC-015340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015342 |  | PASS | test_data/TD-TC-015342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015343 |  | PASS | test_data/TD-TC-015343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015344 |  | PASS | test_data/TD-TC-015344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015346 |  | PASS | test_data/TD-TC-015346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015347 |  | PASS | test_data/TD-TC-015347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015351 |  | PASS | test_data/TD-TC-015351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015352 |  | PASS | test_data/TD-TC-015352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015353 |  | PASS | test_data/TD-TC-015353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015354 |  | PASS | test_data/TD-TC-015354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015355 |  | PASS | test_data/TD-TC-015355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015356 |  | PASS | test_data/TD-TC-015356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015357 |  | PASS | step 1: test_data/TD-TC-015357.step1.auth-only.json; step 2: test_data/TD-TC-015357.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015358 |  | PASS | step 1: test_data/TD-TC-015358.step1.auth-only.json; step 2: test_data/TD-TC-015358.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015359 |  | PASS | step 1: test_data/TD-TC-015359.step1.auth-only.json; step 2: test_data/TD-TC-015359.step2.completion.json; step 3: test_data/TD-TC-015359.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015360 |  | PASS | step 1: test_data/TD-TC-015360.step1.auth-only.json; step 2: test_data/TD-TC-015360.step2.completion.json; step 3: test_data/TD-TC-015360.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015361 |  | PASS | step 1: test_data/TD-TC-015361.step1.auth-only.json; step 2: test_data/TD-TC-015361.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015362 |  | PASS | step 1: test_data/TD-TC-015362.step1.auth-only.json; step 2: test_data/TD-TC-015362.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015363 |  | PASS | step 1: test_data/TD-TC-015363.step1.auth-only.json; step 2: test_data/TD-TC-015363.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015364 |  | PASS | step 1: test_data/TD-TC-015364.step1.auth-only.json; step 2: test_data/TD-TC-015364.step2.cancellation.json; step 3: test_data/TD-TC-015364.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015365 |  | PASS | step 1: test_data/TD-TC-015365.step1.auth-only.json; step 2: test_data/TD-TC-015365.step2.cancellation.json; step 3: test_data/TD-TC-015365.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015366 |  | PASS | step 1: test_data/TD-TC-015366.step1.auth-only.json; step 2: test_data/TD-TC-015366.step2.completion.json; step 3: test_data/TD-TC-015366.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015367 |  | PASS | step 1: test_data/TD-TC-015367.step1.auth-only.json; step 2: test_data/TD-TC-015367.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015369 |  | PASS | step 1: test_data/TD-TC-015369.step1.auth-only.json; step 2: test_data/TD-TC-015369.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015371 |  | PASS | test_data/TD-TC-015371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015373 |  | PASS | test_data/TD-TC-015373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015374 |  | PASS | test_data/TD-TC-015374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015375 |  | PASS | test_data/TD-TC-015375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015376 |  | PASS | test_data/TD-TC-015376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015408 |  | PASS | test_data/TD-TC-015408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015410 |  | PASS | test_data/TD-TC-015410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015411 |  | PASS | test_data/TD-TC-015411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015412 |  | PASS | test_data/TD-TC-015412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015414 |  | PASS | test_data/TD-TC-015414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015415 |  | PASS | test_data/TD-TC-015415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015419 |  | PASS | test_data/TD-TC-015419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015420 |  | PASS | test_data/TD-TC-015420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015421 |  | PASS | test_data/TD-TC-015421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015422 |  | PASS | test_data/TD-TC-015422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015423 |  | PASS | step 1: test_data/TD-TC-015423.step1.auth-only.json; step 2: test_data/TD-TC-015423.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015424 |  | PASS | step 1: test_data/TD-TC-015424.step1.auth-only.json; step 2: test_data/TD-TC-015424.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015425 |  | PASS | step 1: test_data/TD-TC-015425.step1.auth-only.json; step 2: test_data/TD-TC-015425.step2.completion.json; step 3: test_data/TD-TC-015425.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015426 |  | PASS | step 1: test_data/TD-TC-015426.step1.auth-only.json; step 2: test_data/TD-TC-015426.step2.completion.json; step 3: test_data/TD-TC-015426.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015427 |  | PASS | step 1: test_data/TD-TC-015427.step1.auth-only.json; step 2: test_data/TD-TC-015427.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015428 |  | PASS | step 1: test_data/TD-TC-015428.step1.auth-only.json; step 2: test_data/TD-TC-015428.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015429 |  | PASS | step 1: test_data/TD-TC-015429.step1.auth-only.json; step 2: test_data/TD-TC-015429.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015430 |  | PASS | step 1: test_data/TD-TC-015430.step1.auth-only.json; step 2: test_data/TD-TC-015430.step2.cancellation.json; step 3: test_data/TD-TC-015430.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015431 |  | PASS | step 1: test_data/TD-TC-015431.step1.auth-only.json; step 2: test_data/TD-TC-015431.step2.cancellation.json; step 3: test_data/TD-TC-015431.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015432 |  | PASS | step 1: test_data/TD-TC-015432.step1.auth-only.json; step 2: test_data/TD-TC-015432.step2.completion.json; step 3: test_data/TD-TC-015432.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015433 |  | PASS | step 1: test_data/TD-TC-015433.step1.auth-only.json; step 2: test_data/TD-TC-015433.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015435 |  | PASS | step 1: test_data/TD-TC-015435.step1.auth-only.json; step 2: test_data/TD-TC-015435.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015436 |  | PASS | test_data/TD-TC-015436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015437 |  | PASS | test_data/TD-TC-015437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-015439 |  | PASS | test_data/TD-TC-015439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015488 |  | PASS | test_data/TD-TC-015488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015489 |  | PASS | step 1: test_data/TD-TC-015489.step1.balance-inquiry.json; step 2: test_data/TD-TC-015489.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015490 |  | PASS | test_data/TD-TC-015490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015494 |  | PASS | test_data/TD-TC-015494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015495 |  | PASS | step 1: test_data/TD-TC-015495.step1.balance-inquiry.json; step 2: test_data/TD-TC-015495.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-015496 |  | PASS | test_data/TD-TC-015496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-015485 |  | PASS | test_data/TD-TC-015485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-015486 |  | PASS | step 1: test_data/TD-TC-015486.step1.balance-inquiry.json; step 2: test_data/TD-TC-015486.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-015491 |  | PASS | test_data/TD-TC-015491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-015492 |  | PASS | step 1: test_data/TD-TC-015492.step1.balance-inquiry.json; step 2: test_data/TD-TC-015492.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-015493 |  | PASS | test_data/TD-TC-015493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015306 |  | PASS | test_data/TD-TC-015306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015307 |  | PASS | test_data/TD-TC-015307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015308 |  | PASS | step 1: test_data/TD-TC-015308.step1.purchase.json; step 2: test_data/TD-TC-015308.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015309 |  | PASS | step 1: test_data/TD-TC-015309.step1.purchase.json; step 2: test_data/TD-TC-015309.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015310 |  | PASS | step 1: test_data/TD-TC-015310.step1.purchase.json; step 2: test_data/TD-TC-015310.step2.timeout-reversal.json; step 3: test_data/TD-TC-015310.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015311 |  | PASS | step 1: test_data/TD-TC-015311.step1.purchase.json; step 2: test_data/TD-TC-015311.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015312 |  | PASS | step 1: test_data/TD-TC-015312.step1.purchase.json; step 2: test_data/TD-TC-015312.step2.timeout-reversal.json; step 3: test_data/TD-TC-015312.step3.timeout-reversal.json; step 4: test_data/TD-TC-015312.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015313 |  | PASS | step 1: test_data/TD-TC-015313.step1.purchase.json; step 2: test_data/TD-TC-015313.step2.reversal.json; step 3: test_data/TD-TC-015313.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015314 |  | PASS | step 1: test_data/TD-TC-015314.step1.purchase.json; step 2: test_data/TD-TC-015314.step2.timeout-reversal.json; step 3: test_data/TD-TC-015314.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015315 |  | PASS | step 1: test_data/TD-TC-015315.step1.purchase.json; step 2: test_data/TD-TC-015315.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015317 |  | PASS | test_data/TD-TC-015317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015329 |  | PASS | test_data/TD-TC-015329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015330 |  | PASS | test_data/TD-TC-015330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015331 |  | PASS | step 1: test_data/TD-TC-015331.step1.purchase.json; step 2: test_data/TD-TC-015331.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015332 |  | PASS | step 1: test_data/TD-TC-015332.step1.purchase.json; step 2: test_data/TD-TC-015332.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015333 |  | PASS | step 1: test_data/TD-TC-015333.step1.purchase.json; step 2: test_data/TD-TC-015333.step2.timeout-reversal.json; step 3: test_data/TD-TC-015333.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015334 |  | PASS | step 1: test_data/TD-TC-015334.step1.purchase.json; step 2: test_data/TD-TC-015334.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015335 |  | PASS | step 1: test_data/TD-TC-015335.step1.purchase.json; step 2: test_data/TD-TC-015335.step2.timeout-reversal.json; step 3: test_data/TD-TC-015335.step3.timeout-reversal.json; step 4: test_data/TD-TC-015335.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015336 |  | PASS | step 1: test_data/TD-TC-015336.step1.purchase.json; step 2: test_data/TD-TC-015336.step2.reversal.json; step 3: test_data/TD-TC-015336.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015337 |  | PASS | step 1: test_data/TD-TC-015337.step1.purchase.json; step 2: test_data/TD-TC-015337.step2.timeout-reversal.json; step 3: test_data/TD-TC-015337.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015338 |  | PASS | step 1: test_data/TD-TC-015338.step1.purchase.json; step 2: test_data/TD-TC-015338.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015339 |  | PASS | test_data/TD-TC-015339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015295 |  | PASS | test_data/TD-TC-015295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015296 |  | PASS | test_data/TD-TC-015296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015297 |  | PASS | step 1: test_data/TD-TC-015297.step1.purchase.json; step 2: test_data/TD-TC-015297.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015298 |  | PASS | step 1: test_data/TD-TC-015298.step1.purchase.json; step 2: test_data/TD-TC-015298.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015299 |  | PASS | step 1: test_data/TD-TC-015299.step1.purchase.json; step 2: test_data/TD-TC-015299.step2.timeout-reversal.json; step 3: test_data/TD-TC-015299.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015300 |  | PASS | step 1: test_data/TD-TC-015300.step1.purchase.json; step 2: test_data/TD-TC-015300.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015301 |  | PASS | step 1: test_data/TD-TC-015301.step1.purchase.json; step 2: test_data/TD-TC-015301.step2.timeout-reversal.json; step 3: test_data/TD-TC-015301.step3.timeout-reversal.json; step 4: test_data/TD-TC-015301.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015302 |  | PASS | step 1: test_data/TD-TC-015302.step1.purchase.json; step 2: test_data/TD-TC-015302.step2.reversal.json; step 3: test_data/TD-TC-015302.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015303 |  | PASS | step 1: test_data/TD-TC-015303.step1.purchase.json; step 2: test_data/TD-TC-015303.step2.timeout-reversal.json; step 3: test_data/TD-TC-015303.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015304 |  | PASS | step 1: test_data/TD-TC-015304.step1.purchase.json; step 2: test_data/TD-TC-015304.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015318 |  | PASS | test_data/TD-TC-015318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015319 |  | PASS | test_data/TD-TC-015319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015320 |  | PASS | step 1: test_data/TD-TC-015320.step1.purchase.json; step 2: test_data/TD-TC-015320.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015321 |  | PASS | step 1: test_data/TD-TC-015321.step1.purchase.json; step 2: test_data/TD-TC-015321.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015322 |  | PASS | step 1: test_data/TD-TC-015322.step1.purchase.json; step 2: test_data/TD-TC-015322.step2.timeout-reversal.json; step 3: test_data/TD-TC-015322.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015323 |  | PASS | step 1: test_data/TD-TC-015323.step1.purchase.json; step 2: test_data/TD-TC-015323.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015324 |  | PASS | step 1: test_data/TD-TC-015324.step1.purchase.json; step 2: test_data/TD-TC-015324.step2.timeout-reversal.json; step 3: test_data/TD-TC-015324.step3.timeout-reversal.json; step 4: test_data/TD-TC-015324.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015325 |  | PASS | step 1: test_data/TD-TC-015325.step1.purchase.json; step 2: test_data/TD-TC-015325.step2.reversal.json; step 3: test_data/TD-TC-015325.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015326 |  | PASS | step 1: test_data/TD-TC-015326.step1.purchase.json; step 2: test_data/TD-TC-015326.step2.timeout-reversal.json; step 3: test_data/TD-TC-015326.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015327 |  | PASS | step 1: test_data/TD-TC-015327.step1.purchase.json; step 2: test_data/TD-TC-015327.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-015328 |  | PASS | test_data/TD-TC-015328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015476 |  | PASS | test_data/TD-TC-015476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015477 |  | PASS | step 1: test_data/TD-TC-015477.step1.return.json; step 2: test_data/TD-TC-015477.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015478 |  | PASS | test_data/TD-TC-015478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015482 |  | PASS | test_data/TD-TC-015482.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015483 |  | PASS | step 1: test_data/TD-TC-015483.step1.return.json; step 2: test_data/TD-TC-015483.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-015484 |  | PASS | test_data/TD-TC-015484.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-015472 |  | PASS | test_data/TD-TC-015472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-015473 |  | PASS | step 1: test_data/TD-TC-015473.step1.return.json; step 2: test_data/TD-TC-015473.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-015475 |  | PASS | step 1: test_data/TD-TC-015475.step1.return.json; step 2: test_data/TD-TC-015475.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-015479 |  | PASS | test_data/TD-TC-015479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-015480 |  | PASS | step 1: test_data/TD-TC-015480.step1.return.json; step 2: test_data/TD-TC-015480.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-015481 |  | PASS | test_data/TD-TC-015481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015500 |  | PASS | test_data/TD-TC-015500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015501 |  | PASS | step 1: test_data/TD-TC-015501.step1.sv-activation.json; step 2: test_data/TD-TC-015501.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015502 |  | PASS | test_data/TD-TC-015502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-015506 |  | PASS | test_data/TD-TC-015506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-015507 |  | PASS | step 1: test_data/TD-TC-015507.step1.sv-activation.json; step 2: test_data/TD-TC-015507.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-015508 |  | PASS | test_data/TD-TC-015508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-015497 |  | PASS | test_data/TD-TC-015497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-015498 |  | PASS | step 1: test_data/TD-TC-015498.step1.sv-activation.json; step 2: test_data/TD-TC-015498.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL | business_scenario | request | TC-015503 |  | PASS | test_data/TD-TC-015503.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL | business_scenario | request | TC-015504 |  | PASS | step 1: test_data/TD-TC-015504.step1.sv-activation.json; step 2: test_data/TD-TC-015504.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL | business_scenario | request | TC-015505 |  | PASS | test_data/TD-TC-015505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015524 |  | PASS | test_data/TD-TC-015524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015525 |  | PASS | step 1: test_data/TD-TC-015525.step1.sv-balance-merge.json; step 2: test_data/TD-TC-015525.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015526 |  | PASS | test_data/TD-TC-015526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-015530 |  | PASS | test_data/TD-TC-015530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-015531 |  | PASS | step 1: test_data/TD-TC-015531.step1.sv-balance-merge.json; step 2: test_data/TD-TC-015531.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-015532 |  | PASS | test_data/TD-TC-015532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-015521 |  | PASS | test_data/TD-TC-015521.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-015522 |  | PASS | step 1: test_data/TD-TC-015522.step1.sv-balance-merge.json; step 2: test_data/TD-TC-015522.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-015527 |  | PASS | test_data/TD-TC-015527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-015528 |  | PASS | step 1: test_data/TD-TC-015528.step1.sv-balance-merge.json; step 2: test_data/TD-TC-015528.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-015529 |  | PASS | test_data/TD-TC-015529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015512 |  | PASS | test_data/TD-TC-015512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015513 |  | PASS | step 1: test_data/TD-TC-015513.step1.sv-deactivation.json; step 2: test_data/TD-TC-015513.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015514 |  | PASS | test_data/TD-TC-015514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-015518 |  | PASS | test_data/TD-TC-015518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-015519 |  | PASS | step 1: test_data/TD-TC-015519.step1.sv-deactivation.json; step 2: test_data/TD-TC-015519.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-015520 |  | PASS | test_data/TD-TC-015520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-015509 |  | PASS | test_data/TD-TC-015509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-015510 |  | PASS | step 1: test_data/TD-TC-015510.step1.sv-deactivation.json; step 2: test_data/TD-TC-015510.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-015515 |  | PASS | test_data/TD-TC-015515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-015516 |  | PASS | step 1: test_data/TD-TC-015516.step1.sv-deactivation.json; step 2: test_data/TD-TC-015516.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-015517 |  | PASS | test_data/TD-TC-015517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015548 |  | PASS | test_data/TD-TC-015548.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015549 |  | PASS | step 1: test_data/TD-TC-015549.step1.sv-recharge.json; step 2: test_data/TD-TC-015549.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015550 |  | PASS | test_data/TD-TC-015550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-015554 |  | PASS | test_data/TD-TC-015554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-015555 |  | PASS | step 1: test_data/TD-TC-015555.step1.sv-recharge.json; step 2: test_data/TD-TC-015555.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-015556 |  | PASS | test_data/TD-TC-015556.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-015545 |  | PASS | test_data/TD-TC-015545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-015546 |  | PASS | step 1: test_data/TD-TC-015546.step1.sv-recharge.json; step 2: test_data/TD-TC-015546.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-015560 |  | PASS | test_data/TD-TC-015560.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL | business_scenario | request | TC-015551 |  | PASS | test_data/TD-TC-015551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL | business_scenario | request | TC-015552 |  | PASS | step 1: test_data/TD-TC-015552.step1.sv-recharge.json; step 2: test_data/TD-TC-015552.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL | business_scenario | request | TC-015553 |  | PASS | test_data/TD-TC-015553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015536 |  | PASS | test_data/TD-TC-015536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015537 |  | PASS | step 1: test_data/TD-TC-015537.step1.sv-replace-card.json; step 2: test_data/TD-TC-015537.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015538 |  | PASS | test_data/TD-TC-015538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-015542 |  | PASS | test_data/TD-TC-015542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-015543 |  | PASS | step 1: test_data/TD-TC-015543.step1.sv-replace-card.json; step 2: test_data/TD-TC-015543.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-015544 |  | PASS | test_data/TD-TC-015544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-015533 |  | PASS | test_data/TD-TC-015533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-015534 |  | PASS | step 1: test_data/TD-TC-015534.step1.sv-replace-card.json; step 2: test_data/TD-TC-015534.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-015559 |  | PASS | test_data/TD-TC-015559.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-015539 |  | PASS | test_data/TD-TC-015539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-015540 |  | PASS | step 1: test_data/TD-TC-015540.step1.sv-replace-card.json; step 2: test_data/TD-TC-015540.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-015541 |  | PASS | test_data/TD-TC-015541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-015558 |  | PASS | test_data/TD-TC-015558.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-AD4F726F | BUYPASS ATL105 PayPoint Stored Value | TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-AD4F726F — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 PayPoint Stored Value
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015377** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015377.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015379** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015379.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015380** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015380.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015381** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015381.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015383** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015383.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015384** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015384.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015388** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015388.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015389** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015389.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015390** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015390.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015391** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015391.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015391.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015391.step2.cancellation.json`
  - **TC-015392** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015392.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015392.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015392.step2.completion.json`
  - **TC-015393** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015393.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015393.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015393.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015393.step3.reversal.json`
  - **TC-015394** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015394.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015394.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015394.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015394.step3.timeout-reversal.json`
  - **TC-015395** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015395.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015395.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015395.step2.completion.json`
  - **TC-015396** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015396.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015396.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015396.step2.completion.json`
  - **TC-015397** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015397.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015397.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015397.step2.split-tender.json`
  - **TC-015398** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015398.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015398.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015398.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015398.step3.cancellation.json`
  - **TC-015399** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015399.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015399.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015399.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015399.step3.totals.json`
  - **TC-015400** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015400.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015400.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015400.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015400.step3.totals.json`
  - **TC-015401** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015401.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015401.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015401.step2.totals.json`
  - **TC-015403** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015403.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015403.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015403.step2.completion.json`
  - **TC-015404** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015404.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015405** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015405.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015407** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe — TC-015407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015407.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015440** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015440.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015442** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015442.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015443** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015443.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015444** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015444.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015446** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015446.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015447** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015447.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015451** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015451.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015452** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015452.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015453** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015453.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015454** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015454.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015455** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015455.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015455.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015455.step2.cancellation.json`
  - **TC-015456** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015456.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015456.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015456.step2.completion.json`
  - **TC-015457** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015457.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015457.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015457.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015457.step3.reversal.json`
  - **TC-015458** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015458.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015458.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015458.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015458.step3.timeout-reversal.json`
  - **TC-015459** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015459.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015459.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015459.step2.completion.json`
  - **TC-015460** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015460.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015460.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015460.step2.completion.json`
  - **TC-015461** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015461.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015461.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015461.step2.split-tender.json`
  - **TC-015462** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015462.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015462.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015462.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015462.step3.cancellation.json`
  - **TC-015463** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015463.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015463.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015463.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015463.step3.totals.json`
  - **TC-015464** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015464.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015464.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015464.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015464.step3.totals.json`
  - **TC-015465** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015465.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015465.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015465.step2.totals.json`
  - **TC-015467** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015467.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015467.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015467.step2.completion.json`
  - **TC-015468** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015468.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015469** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015469.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015471** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015471.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015557** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-015557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015557.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 128` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015340** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015340.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015342** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015342.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015343** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015343.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015344** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015344.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015346** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015346.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015347** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015347.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015351** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015351.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015352** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015352.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015353** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015353.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015354** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015354.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015355** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015355.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015356** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015356.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015357** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015357.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015357.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015357.step2.cancellation.json`
  - **TC-015358** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015358.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015358.step2.completion.json`
  - **TC-015359** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015359.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015359.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015359.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015359.step3.reversal.json`
  - **TC-015360** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015360.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015360.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015360.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015360.step3.timeout-reversal.json`
  - **TC-015361** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015361.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015361.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015361.step2.completion.json`
  - **TC-015362** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015362.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015362.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015362.step2.completion.json`
  - **TC-015363** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015363.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015363.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015363.step2.split-tender.json`
  - **TC-015364** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015364.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015364.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015364.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015364.step3.cancellation.json`
  - **TC-015365** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015365.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015365.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015365.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015365.step3.totals.json`
  - **TC-015366** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015366.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015366.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015366.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015366.step3.totals.json`
  - **TC-015367** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015367.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015367.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015367.step2.totals.json`
  - **TC-015369** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015369.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015369.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015369.step2.completion.json`
  - **TC-015371** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015371.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015373** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015373.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015374** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015374.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015375** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015375.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015376** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe — TC-015376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015376.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015408** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015408.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015410** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015410.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015411** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015411.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015412** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015412.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015414** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015414.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015415** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015415.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015419** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015419.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015420** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015420.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015421** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015421.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015422** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015422.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015423** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015423.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015423.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015423.step2.cancellation.json`
  - **TC-015424** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015424.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015424.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015424.step2.completion.json`
  - **TC-015425** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015425.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015425.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015425.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015425.step3.reversal.json`
  - **TC-015426** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015426.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015426.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015426.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015426.step3.timeout-reversal.json`
  - **TC-015427** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015427.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015427.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015427.step2.completion.json`
  - **TC-015428** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015428.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015428.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015428.step2.completion.json`
  - **TC-015429** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015429.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015429.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015429.step2.split-tender.json`
  - **TC-015430** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015430.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015430.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015430.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015430.step3.cancellation.json`
  - **TC-015431** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015431.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015431.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015431.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015431.step3.totals.json`
  - **TC-015432** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015432.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015432.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015432.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015432.step3.totals.json`
  - **TC-015433** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015433.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015433.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015433.step2.totals.json`
  - **TC-015435** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015435.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015435.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015435.step2.completion.json`
  - **TC-015436** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015436.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015437** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015437.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015439** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed — TC-015439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015439.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015488** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-015488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015488.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015489** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-015489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015489.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015489.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015489.step2.totals.json`
  - **TC-015490** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-015490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015490.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015494** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-015494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015494.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015495** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-015495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015495.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015495.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015495.step2.totals.json`
  - **TC-015496** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-015496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015496.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015485** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe — TC-015485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015485.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015486** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe — TC-015486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015486.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015486.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015486.step2.totals.json`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015491** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed — TC-015491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015491.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015492** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed — TC-015492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015492.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-015492.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015492.step2.totals.json`
  - **TC-015493** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed — TC-015493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015493.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015306** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015306.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015307** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015307.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015308** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015308.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015308.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015308.step2.reversal.json`
  - **TC-015309** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015309.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015309.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015309.step2.timeout-reversal.json`
  - **TC-015310** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015310.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015310.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015310.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015310.step3.purchase.json`
  - **TC-015311** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015311.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015311.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015311.step2.timeout-reversal.json`
  - **TC-015312** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015312.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015312.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015312.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015312.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015312.step4.timeout-reversal.json`
  - **TC-015313** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015313.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015313.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015313.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015313.step3.totals.json`
  - **TC-015314** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015314.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015314.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015314.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015314.step3.totals.json`
  - **TC-015315** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015315.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015315.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015315.step2.totals.json`
  - **TC-015317** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-015317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015317.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015329** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015329.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015330** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015330.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015331** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015331.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015331.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015331.step2.reversal.json`
  - **TC-015332** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015332.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015332.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015332.step2.timeout-reversal.json`
  - **TC-015333** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015333.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015333.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015333.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015333.step3.purchase.json`
  - **TC-015334** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015334.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015334.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015334.step2.timeout-reversal.json`
  - **TC-015335** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015335.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015335.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015335.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015335.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015335.step4.timeout-reversal.json`
  - **TC-015336** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015336.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015336.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015336.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015336.step3.totals.json`
  - **TC-015337** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015337.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015337.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015337.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015337.step3.totals.json`
  - **TC-015338** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015338.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015338.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015338.step2.totals.json`
  - **TC-015339** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-015339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015339.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015295** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015295.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015296** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015296.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015297** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015297.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015297.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015297.step2.reversal.json`
  - **TC-015298** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015298.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015298.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015298.step2.timeout-reversal.json`
  - **TC-015299** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015299.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015299.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015299.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015299.step3.purchase.json`
  - **TC-015300** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015300.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015300.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015300.step2.timeout-reversal.json`
  - **TC-015301** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015301.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015301.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015301.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015301.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015301.step4.timeout-reversal.json`
  - **TC-015302** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015302.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015302.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015302.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015302.step3.totals.json`
  - **TC-015303** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015303.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015303.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015303.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015303.step3.totals.json`
  - **TC-015304** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe — TC-015304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015304.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015304.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015304.step2.totals.json`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015318** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015318.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015319** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015319.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015320** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015320.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015320.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015320.step2.reversal.json`
  - **TC-015321** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015321.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015321.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015321.step2.timeout-reversal.json`
  - **TC-015322** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015322.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015322.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015322.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015322.step3.purchase.json`
  - **TC-015323** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015323.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015323.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015323.step2.timeout-reversal.json`
  - **TC-015324** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015324.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015324.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015324.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015324.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015324.step4.timeout-reversal.json`
  - **TC-015325** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015325.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015325.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015325.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015325.step3.totals.json`
  - **TC-015326** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015326.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015326.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015326.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015326.step3.totals.json`
  - **TC-015327** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015327.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015327.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015327.step2.totals.json`
  - **TC-015328** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed — TC-015328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015328.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015476** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-015476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015476.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015477** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-015477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015477.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015477.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015477.step2.totals.json`
  - **TC-015478** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-015478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015478.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015482** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-015482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015482.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015483** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-015483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015483.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015483.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015483.step2.totals.json`
  - **TC-015484** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-015484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015484.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015472** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe — TC-015472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015472.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015473** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe — TC-015473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015473.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015473.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015473.step2.totals.json`
  - **TC-015475** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe — TC-015475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015475.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015475.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-015475.step2.void-return.json`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015479** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed — TC-015479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015479.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015480** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed — TC-015480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015480.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-015480.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015480.step2.totals.json`
  - **TC-015481** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed — TC-015481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015481.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015500** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe — TC-015500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015500.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015501** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe — TC-015501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015501.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-015501.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015501.step2.totals.json`
  - **TC-015502** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe — TC-015502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015502.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015506** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device — TC-015506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015507** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device — TC-015507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015507.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-015507.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015507.step2.totals.json`
  - **TC-015508** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device — TC-015508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015508.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015497** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe — TC-015497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015497.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015498** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe — TC-015498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015498.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-015498.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015498.step2.totals.json`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015503** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed — TC-015503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015503.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015504** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed — TC-015504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015504.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-015504.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015504.step2.totals.json`
  - **TC-015505** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed — TC-015505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015505.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015524** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe — TC-015524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015524.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015525** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe — TC-015525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015525.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-015525.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015525.step2.totals.json`
  - **TC-015526** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe — TC-015526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015526.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015530** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-015530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015530.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015531** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-015531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015531.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-015531.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015531.step2.totals.json`
  - **TC-015532** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-015532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015532.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015521** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe — TC-015521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015521.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015522** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe — TC-015522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015522.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-015522.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015522.step2.totals.json`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015527** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed — TC-015527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015527.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015528** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed — TC-015528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015528.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-015528.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015528.step2.totals.json`
  - **TC-015529** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed — TC-015529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015529.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015512** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe — TC-015512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015512.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015513** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe — TC-015513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015513.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-015513.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015513.step2.totals.json`
  - **TC-015514** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe — TC-015514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015514.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015518** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device — TC-015518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015518.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015519** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device — TC-015519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015519.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-015519.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015519.step2.totals.json`
  - **TC-015520** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device — TC-015520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015520.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015509** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe — TC-015509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015509.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015510** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe — TC-015510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015510.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-015510.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015510.step2.totals.json`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015515** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed — TC-015515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015515.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015516** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed — TC-015516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015516.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-015516.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015516.step2.totals.json`
  - **TC-015517** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed — TC-015517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015517.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015548** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe — TC-015548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015548.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015549** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe — TC-015549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015549.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-015549.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015549.step2.totals.json`
  - **TC-015550** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe — TC-015550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015550.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015554** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-015554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015554.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015555** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-015555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015555.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-015555.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015555.step2.totals.json`
  - **TC-015556** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-015556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015556.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015545** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe — TC-015545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015545.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015546** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe — TC-015546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015546.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-015546.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015546.step2.totals.json`
  - **TC-015560** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe — TC-015560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015560.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015551** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed — TC-015551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015551.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-015552** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed — TC-015552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015552.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-015552.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015552.step2.totals.json`
  - **TC-015553** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed — TC-015553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015553.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015536** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe — TC-015536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015536.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015537** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe — TC-015537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015537.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-015537.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015537.step2.totals.json`
  - **TC-015538** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe — TC-015538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015538.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015542** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device — TC-015542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015542.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015543** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device — TC-015543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015543.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-015543.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015543.step2.totals.json`
  - **TC-015544** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device — TC-015544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015544.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015533** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe — TC-015533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015533.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015534** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe — TC-015534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015534.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-015534.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015534.step2.totals.json`
  - **TC-015559** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe — TC-015559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015559.json` — 3 segments, 21 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015539** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed — TC-015539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015539.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015540** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed — TC-015540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015540.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-015540.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015540.step2.totals.json`
  - **TC-015541** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed — TC-015541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015541.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-015558** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed — TC-015558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015558.json` — 3 segments, 22 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 077` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@MCC_6051** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@MCC_6211** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-PAYPOINT-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 PayPoint Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
