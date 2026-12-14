# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-cc3947dd7a` · Filter `full-atl105` · Selection `{"network": ["NETSPEND"], "platform": ["BUYPASS"], "program": ["STORED_VALUE"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:43:23.554058+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:43:30.050514+00:00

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
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008502 |  | PASS | test_data/TD-TC-008502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008504 |  | PASS | test_data/TD-TC-008504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008505 |  | PASS | test_data/TD-TC-008505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008506 |  | PASS | test_data/TD-TC-008506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008508 |  | PASS | test_data/TD-TC-008508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008509 |  | PASS | test_data/TD-TC-008509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008513 |  | PASS | test_data/TD-TC-008513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008514 |  | PASS | test_data/TD-TC-008514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008515 |  | PASS | test_data/TD-TC-008515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008516 |  | PASS | step 1: test_data/TD-TC-008516.step1.auth-only.json; step 2: test_data/TD-TC-008516.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008517 |  | PASS | step 1: test_data/TD-TC-008517.step1.auth-only.json; step 2: test_data/TD-TC-008517.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008518 |  | PASS | step 1: test_data/TD-TC-008518.step1.auth-only.json; step 2: test_data/TD-TC-008518.step2.completion.json; step 3: test_data/TD-TC-008518.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008519 |  | PASS | step 1: test_data/TD-TC-008519.step1.auth-only.json; step 2: test_data/TD-TC-008519.step2.completion.json; step 3: test_data/TD-TC-008519.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008520 |  | PASS | step 1: test_data/TD-TC-008520.step1.auth-only.json; step 2: test_data/TD-TC-008520.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008521 |  | PASS | step 1: test_data/TD-TC-008521.step1.auth-only.json; step 2: test_data/TD-TC-008521.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008522 |  | PASS | step 1: test_data/TD-TC-008522.step1.auth-only.json; step 2: test_data/TD-TC-008522.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008523 |  | PASS | step 1: test_data/TD-TC-008523.step1.auth-only.json; step 2: test_data/TD-TC-008523.step2.cancellation.json; step 3: test_data/TD-TC-008523.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008524 |  | PASS | step 1: test_data/TD-TC-008524.step1.auth-only.json; step 2: test_data/TD-TC-008524.step2.cancellation.json; step 3: test_data/TD-TC-008524.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008525 |  | PASS | step 1: test_data/TD-TC-008525.step1.auth-only.json; step 2: test_data/TD-TC-008525.step2.completion.json; step 3: test_data/TD-TC-008525.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008526 |  | PASS | step 1: test_data/TD-TC-008526.step1.auth-only.json; step 2: test_data/TD-TC-008526.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008528 |  | PASS | step 1: test_data/TD-TC-008528.step1.auth-only.json; step 2: test_data/TD-TC-008528.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008529 |  | PASS | test_data/TD-TC-008529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008530 |  | PASS | test_data/TD-TC-008530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008532 |  | PASS | test_data/TD-TC-008532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008565 |  | PASS | test_data/TD-TC-008565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008567 |  | PASS | test_data/TD-TC-008567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008568 |  | PASS | test_data/TD-TC-008568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008569 |  | PASS | test_data/TD-TC-008569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008571 |  | PASS | test_data/TD-TC-008571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008572 |  | PASS | test_data/TD-TC-008572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008576 |  | PASS | test_data/TD-TC-008576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008577 |  | PASS | test_data/TD-TC-008577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008578 |  | PASS | test_data/TD-TC-008578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008579 |  | PASS | test_data/TD-TC-008579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008580 |  | PASS | step 1: test_data/TD-TC-008580.step1.auth-only.json; step 2: test_data/TD-TC-008580.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008581 |  | PASS | step 1: test_data/TD-TC-008581.step1.auth-only.json; step 2: test_data/TD-TC-008581.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008582 |  | PASS | step 1: test_data/TD-TC-008582.step1.auth-only.json; step 2: test_data/TD-TC-008582.step2.completion.json; step 3: test_data/TD-TC-008582.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008583 |  | PASS | step 1: test_data/TD-TC-008583.step1.auth-only.json; step 2: test_data/TD-TC-008583.step2.completion.json; step 3: test_data/TD-TC-008583.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008584 |  | PASS | step 1: test_data/TD-TC-008584.step1.auth-only.json; step 2: test_data/TD-TC-008584.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008585 |  | PASS | step 1: test_data/TD-TC-008585.step1.auth-only.json; step 2: test_data/TD-TC-008585.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008586 |  | PASS | step 1: test_data/TD-TC-008586.step1.auth-only.json; step 2: test_data/TD-TC-008586.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008587 |  | PASS | step 1: test_data/TD-TC-008587.step1.auth-only.json; step 2: test_data/TD-TC-008587.step2.cancellation.json; step 3: test_data/TD-TC-008587.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008588 |  | PASS | step 1: test_data/TD-TC-008588.step1.auth-only.json; step 2: test_data/TD-TC-008588.step2.cancellation.json; step 3: test_data/TD-TC-008588.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008589 |  | PASS | step 1: test_data/TD-TC-008589.step1.auth-only.json; step 2: test_data/TD-TC-008589.step2.completion.json; step 3: test_data/TD-TC-008589.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008590 |  | PASS | step 1: test_data/TD-TC-008590.step1.auth-only.json; step 2: test_data/TD-TC-008590.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008592 |  | PASS | step 1: test_data/TD-TC-008592.step1.auth-only.json; step 2: test_data/TD-TC-008592.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008593 |  | PASS | test_data/TD-TC-008593.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008594 |  | PASS | test_data/TD-TC-008594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008596 |  | PASS | test_data/TD-TC-008596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008682 |  | PASS | test_data/TD-TC-008682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008465 |  | PASS | test_data/TD-TC-008465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008467 |  | PASS | test_data/TD-TC-008467.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008468 |  | PASS | test_data/TD-TC-008468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008469 |  | PASS | test_data/TD-TC-008469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008471 |  | PASS | test_data/TD-TC-008471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008472 |  | PASS | test_data/TD-TC-008472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008476 |  | PASS | test_data/TD-TC-008476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008477 |  | PASS | test_data/TD-TC-008477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008478 |  | PASS | test_data/TD-TC-008478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008479 |  | PASS | test_data/TD-TC-008479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008480 |  | PASS | test_data/TD-TC-008480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008481 |  | PASS | test_data/TD-TC-008481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008482 |  | PASS | step 1: test_data/TD-TC-008482.step1.auth-only.json; step 2: test_data/TD-TC-008482.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008483 |  | PASS | step 1: test_data/TD-TC-008483.step1.auth-only.json; step 2: test_data/TD-TC-008483.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008484 |  | PASS | step 1: test_data/TD-TC-008484.step1.auth-only.json; step 2: test_data/TD-TC-008484.step2.completion.json; step 3: test_data/TD-TC-008484.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008485 |  | PASS | step 1: test_data/TD-TC-008485.step1.auth-only.json; step 2: test_data/TD-TC-008485.step2.completion.json; step 3: test_data/TD-TC-008485.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008486 |  | PASS | step 1: test_data/TD-TC-008486.step1.auth-only.json; step 2: test_data/TD-TC-008486.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008487 |  | PASS | step 1: test_data/TD-TC-008487.step1.auth-only.json; step 2: test_data/TD-TC-008487.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008488 |  | PASS | step 1: test_data/TD-TC-008488.step1.auth-only.json; step 2: test_data/TD-TC-008488.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008489 |  | PASS | step 1: test_data/TD-TC-008489.step1.auth-only.json; step 2: test_data/TD-TC-008489.step2.cancellation.json; step 3: test_data/TD-TC-008489.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008490 |  | PASS | step 1: test_data/TD-TC-008490.step1.auth-only.json; step 2: test_data/TD-TC-008490.step2.cancellation.json; step 3: test_data/TD-TC-008490.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008491 |  | PASS | step 1: test_data/TD-TC-008491.step1.auth-only.json; step 2: test_data/TD-TC-008491.step2.completion.json; step 3: test_data/TD-TC-008491.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008492 |  | PASS | step 1: test_data/TD-TC-008492.step1.auth-only.json; step 2: test_data/TD-TC-008492.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008494 |  | PASS | step 1: test_data/TD-TC-008494.step1.auth-only.json; step 2: test_data/TD-TC-008494.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008496 |  | PASS | test_data/TD-TC-008496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008498 |  | PASS | test_data/TD-TC-008498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008499 |  | PASS | test_data/TD-TC-008499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008500 |  | PASS | test_data/TD-TC-008500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008501 |  | PASS | test_data/TD-TC-008501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008533 |  | PASS | test_data/TD-TC-008533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008535 |  | PASS | test_data/TD-TC-008535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008536 |  | PASS | test_data/TD-TC-008536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008537 |  | PASS | test_data/TD-TC-008537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008539 |  | PASS | test_data/TD-TC-008539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008540 |  | PASS | test_data/TD-TC-008540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008544 |  | PASS | test_data/TD-TC-008544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008545 |  | PASS | test_data/TD-TC-008545.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008546 |  | PASS | test_data/TD-TC-008546.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008547 |  | PASS | test_data/TD-TC-008547.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008548 |  | PASS | step 1: test_data/TD-TC-008548.step1.auth-only.json; step 2: test_data/TD-TC-008548.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008549 |  | PASS | step 1: test_data/TD-TC-008549.step1.auth-only.json; step 2: test_data/TD-TC-008549.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008550 |  | PASS | step 1: test_data/TD-TC-008550.step1.auth-only.json; step 2: test_data/TD-TC-008550.step2.completion.json; step 3: test_data/TD-TC-008550.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008551 |  | PASS | step 1: test_data/TD-TC-008551.step1.auth-only.json; step 2: test_data/TD-TC-008551.step2.completion.json; step 3: test_data/TD-TC-008551.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008552 |  | PASS | step 1: test_data/TD-TC-008552.step1.auth-only.json; step 2: test_data/TD-TC-008552.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008553 |  | PASS | step 1: test_data/TD-TC-008553.step1.auth-only.json; step 2: test_data/TD-TC-008553.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008554 |  | PASS | step 1: test_data/TD-TC-008554.step1.auth-only.json; step 2: test_data/TD-TC-008554.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008555 |  | PASS | step 1: test_data/TD-TC-008555.step1.auth-only.json; step 2: test_data/TD-TC-008555.step2.cancellation.json; step 3: test_data/TD-TC-008555.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008556 |  | PASS | step 1: test_data/TD-TC-008556.step1.auth-only.json; step 2: test_data/TD-TC-008556.step2.cancellation.json; step 3: test_data/TD-TC-008556.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008557 |  | PASS | step 1: test_data/TD-TC-008557.step1.auth-only.json; step 2: test_data/TD-TC-008557.step2.completion.json; step 3: test_data/TD-TC-008557.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008558 |  | PASS | step 1: test_data/TD-TC-008558.step1.auth-only.json; step 2: test_data/TD-TC-008558.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008560 |  | PASS | step 1: test_data/TD-TC-008560.step1.auth-only.json; step 2: test_data/TD-TC-008560.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008561 |  | PASS | test_data/TD-TC-008561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008562 |  | PASS | test_data/TD-TC-008562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL | business_scenario | request | TC-008564 |  | PASS | test_data/TD-TC-008564.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008613 |  | PASS | test_data/TD-TC-008613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008614 |  | PASS | step 1: test_data/TD-TC-008614.step1.balance-inquiry.json; step 2: test_data/TD-TC-008614.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008615 |  | PASS | test_data/TD-TC-008615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-008619 |  | PASS | test_data/TD-TC-008619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-008620 |  | PASS | step 1: test_data/TD-TC-008620.step1.balance-inquiry.json; step 2: test_data/TD-TC-008620.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-008621 |  | PASS | test_data/TD-TC-008621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-008610 |  | PASS | test_data/TD-TC-008610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-008611 |  | PASS | step 1: test_data/TD-TC-008611.step1.balance-inquiry.json; step 2: test_data/TD-TC-008611.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-008616 |  | PASS | test_data/TD-TC-008616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-008617 |  | PASS | step 1: test_data/TD-TC-008617.step1.balance-inquiry.json; step 2: test_data/TD-TC-008617.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-008618 |  | PASS | test_data/TD-TC-008618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008431 |  | PASS | test_data/TD-TC-008431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008432 |  | PASS | test_data/TD-TC-008432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008433 |  | PASS | step 1: test_data/TD-TC-008433.step1.purchase.json; step 2: test_data/TD-TC-008433.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008434 |  | PASS | step 1: test_data/TD-TC-008434.step1.purchase.json; step 2: test_data/TD-TC-008434.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008435 |  | PASS | step 1: test_data/TD-TC-008435.step1.purchase.json; step 2: test_data/TD-TC-008435.step2.timeout-reversal.json; step 3: test_data/TD-TC-008435.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008436 |  | PASS | step 1: test_data/TD-TC-008436.step1.purchase.json; step 2: test_data/TD-TC-008436.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008437 |  | PASS | step 1: test_data/TD-TC-008437.step1.purchase.json; step 2: test_data/TD-TC-008437.step2.timeout-reversal.json; step 3: test_data/TD-TC-008437.step3.timeout-reversal.json; step 4: test_data/TD-TC-008437.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008438 |  | PASS | step 1: test_data/TD-TC-008438.step1.purchase.json; step 2: test_data/TD-TC-008438.step2.reversal.json; step 3: test_data/TD-TC-008438.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008439 |  | PASS | step 1: test_data/TD-TC-008439.step1.purchase.json; step 2: test_data/TD-TC-008439.step2.timeout-reversal.json; step 3: test_data/TD-TC-008439.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008440 |  | PASS | step 1: test_data/TD-TC-008440.step1.purchase.json; step 2: test_data/TD-TC-008440.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008442 |  | PASS | test_data/TD-TC-008442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008454 |  | PASS | test_data/TD-TC-008454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008455 |  | PASS | test_data/TD-TC-008455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008456 |  | PASS | step 1: test_data/TD-TC-008456.step1.purchase.json; step 2: test_data/TD-TC-008456.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008457 |  | PASS | step 1: test_data/TD-TC-008457.step1.purchase.json; step 2: test_data/TD-TC-008457.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008458 |  | PASS | step 1: test_data/TD-TC-008458.step1.purchase.json; step 2: test_data/TD-TC-008458.step2.timeout-reversal.json; step 3: test_data/TD-TC-008458.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008459 |  | PASS | step 1: test_data/TD-TC-008459.step1.purchase.json; step 2: test_data/TD-TC-008459.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008460 |  | PASS | step 1: test_data/TD-TC-008460.step1.purchase.json; step 2: test_data/TD-TC-008460.step2.timeout-reversal.json; step 3: test_data/TD-TC-008460.step3.timeout-reversal.json; step 4: test_data/TD-TC-008460.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008461 |  | PASS | step 1: test_data/TD-TC-008461.step1.purchase.json; step 2: test_data/TD-TC-008461.step2.reversal.json; step 3: test_data/TD-TC-008461.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008462 |  | PASS | step 1: test_data/TD-TC-008462.step1.purchase.json; step 2: test_data/TD-TC-008462.step2.timeout-reversal.json; step 3: test_data/TD-TC-008462.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008463 |  | PASS | step 1: test_data/TD-TC-008463.step1.purchase.json; step 2: test_data/TD-TC-008463.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008464 |  | PASS | test_data/TD-TC-008464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008420 |  | PASS | test_data/TD-TC-008420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008421 |  | PASS | test_data/TD-TC-008421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008422 |  | PASS | step 1: test_data/TD-TC-008422.step1.purchase.json; step 2: test_data/TD-TC-008422.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008423 |  | PASS | step 1: test_data/TD-TC-008423.step1.purchase.json; step 2: test_data/TD-TC-008423.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008424 |  | PASS | step 1: test_data/TD-TC-008424.step1.purchase.json; step 2: test_data/TD-TC-008424.step2.timeout-reversal.json; step 3: test_data/TD-TC-008424.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008425 |  | PASS | step 1: test_data/TD-TC-008425.step1.purchase.json; step 2: test_data/TD-TC-008425.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008426 |  | PASS | step 1: test_data/TD-TC-008426.step1.purchase.json; step 2: test_data/TD-TC-008426.step2.timeout-reversal.json; step 3: test_data/TD-TC-008426.step3.timeout-reversal.json; step 4: test_data/TD-TC-008426.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008427 |  | PASS | step 1: test_data/TD-TC-008427.step1.purchase.json; step 2: test_data/TD-TC-008427.step2.reversal.json; step 3: test_data/TD-TC-008427.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008428 |  | PASS | step 1: test_data/TD-TC-008428.step1.purchase.json; step 2: test_data/TD-TC-008428.step2.timeout-reversal.json; step 3: test_data/TD-TC-008428.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008429 |  | PASS | step 1: test_data/TD-TC-008429.step1.purchase.json; step 2: test_data/TD-TC-008429.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008443 |  | PASS | test_data/TD-TC-008443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008444 |  | PASS | test_data/TD-TC-008444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008445 |  | PASS | step 1: test_data/TD-TC-008445.step1.purchase.json; step 2: test_data/TD-TC-008445.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008446 |  | PASS | step 1: test_data/TD-TC-008446.step1.purchase.json; step 2: test_data/TD-TC-008446.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008447 |  | PASS | step 1: test_data/TD-TC-008447.step1.purchase.json; step 2: test_data/TD-TC-008447.step2.timeout-reversal.json; step 3: test_data/TD-TC-008447.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008448 |  | PASS | step 1: test_data/TD-TC-008448.step1.purchase.json; step 2: test_data/TD-TC-008448.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008449 |  | PASS | step 1: test_data/TD-TC-008449.step1.purchase.json; step 2: test_data/TD-TC-008449.step2.timeout-reversal.json; step 3: test_data/TD-TC-008449.step3.timeout-reversal.json; step 4: test_data/TD-TC-008449.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008450 |  | PASS | step 1: test_data/TD-TC-008450.step1.purchase.json; step 2: test_data/TD-TC-008450.step2.reversal.json; step 3: test_data/TD-TC-008450.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008451 |  | PASS | step 1: test_data/TD-TC-008451.step1.purchase.json; step 2: test_data/TD-TC-008451.step2.timeout-reversal.json; step 3: test_data/TD-TC-008451.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008452 |  | PASS | step 1: test_data/TD-TC-008452.step1.purchase.json; step 2: test_data/TD-TC-008452.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL | business_scenario | request | TC-008453 |  | PASS | test_data/TD-TC-008453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008601 |  | PASS | test_data/TD-TC-008601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008602 |  | PASS | step 1: test_data/TD-TC-008602.step1.return.json; step 2: test_data/TD-TC-008602.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008603 |  | PASS | test_data/TD-TC-008603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008607 |  | PASS | test_data/TD-TC-008607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008608 |  | PASS | step 1: test_data/TD-TC-008608.step1.return.json; step 2: test_data/TD-TC-008608.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008609 |  | PASS | test_data/TD-TC-008609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE | business_scenario | request | TC-008597 |  | PASS | test_data/TD-TC-008597.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE | business_scenario | request | TC-008598 |  | PASS | step 1: test_data/TD-TC-008598.step1.return.json; step 2: test_data/TD-TC-008598.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE | business_scenario | request | TC-008600 |  | PASS | step 1: test_data/TD-TC-008600.step1.return.json; step 2: test_data/TD-TC-008600.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL | business_scenario | request | TC-008604 |  | PASS | test_data/TD-TC-008604.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL | business_scenario | request | TC-008605 |  | PASS | step 1: test_data/TD-TC-008605.step1.return.json; step 2: test_data/TD-TC-008605.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL | business_scenario | request | TC-008606 |  | PASS | test_data/TD-TC-008606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008625 |  | PASS | test_data/TD-TC-008625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008626 |  | PASS | step 1: test_data/TD-TC-008626.step1.sv-activation.json; step 2: test_data/TD-TC-008626.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008627 |  | PASS | test_data/TD-TC-008627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008631 |  | PASS | test_data/TD-TC-008631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008632 |  | PASS | step 1: test_data/TD-TC-008632.step1.sv-activation.json; step 2: test_data/TD-TC-008632.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008633 |  | PASS | test_data/TD-TC-008633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-008622 |  | PASS | test_data/TD-TC-008622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-008623 |  | PASS | step 1: test_data/TD-TC-008623.step1.sv-activation.json; step 2: test_data/TD-TC-008623.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL | business_scenario | request | TC-008628 |  | PASS | test_data/TD-TC-008628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL | business_scenario | request | TC-008629 |  | PASS | step 1: test_data/TD-TC-008629.step1.sv-activation.json; step 2: test_data/TD-TC-008629.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL | business_scenario | request | TC-008630 |  | PASS | test_data/TD-TC-008630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008649 |  | PASS | test_data/TD-TC-008649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008650 |  | PASS | step 1: test_data/TD-TC-008650.step1.sv-balance-merge.json; step 2: test_data/TD-TC-008650.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008651 |  | PASS | test_data/TD-TC-008651.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-008655 |  | PASS | test_data/TD-TC-008655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-008656 |  | PASS | step 1: test_data/TD-TC-008656.step1.sv-balance-merge.json; step 2: test_data/TD-TC-008656.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-008657 |  | PASS | test_data/TD-TC-008657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-008646 |  | PASS | test_data/TD-TC-008646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-008647 |  | PASS | step 1: test_data/TD-TC-008647.step1.sv-balance-merge.json; step 2: test_data/TD-TC-008647.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-008652 |  | PASS | test_data/TD-TC-008652.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-008653 |  | PASS | step 1: test_data/TD-TC-008653.step1.sv-balance-merge.json; step 2: test_data/TD-TC-008653.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-008654 |  | PASS | test_data/TD-TC-008654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008637 |  | PASS | test_data/TD-TC-008637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008638 |  | PASS | step 1: test_data/TD-TC-008638.step1.sv-deactivation.json; step 2: test_data/TD-TC-008638.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008639 |  | PASS | test_data/TD-TC-008639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008643 |  | PASS | test_data/TD-TC-008643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008644 |  | PASS | step 1: test_data/TD-TC-008644.step1.sv-deactivation.json; step 2: test_data/TD-TC-008644.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-008645 |  | PASS | test_data/TD-TC-008645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-008634 |  | PASS | test_data/TD-TC-008634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-008635 |  | PASS | step 1: test_data/TD-TC-008635.step1.sv-deactivation.json; step 2: test_data/TD-TC-008635.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-008640 |  | PASS | test_data/TD-TC-008640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-008641 |  | PASS | step 1: test_data/TD-TC-008641.step1.sv-deactivation.json; step 2: test_data/TD-TC-008641.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-008642 |  | PASS | test_data/TD-TC-008642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008673 |  | PASS | test_data/TD-TC-008673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008674 |  | PASS | step 1: test_data/TD-TC-008674.step1.sv-recharge.json; step 2: test_data/TD-TC-008674.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008675 |  | PASS | test_data/TD-TC-008675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-008679 |  | PASS | test_data/TD-TC-008679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-008680 |  | PASS | step 1: test_data/TD-TC-008680.step1.sv-recharge.json; step 2: test_data/TD-TC-008680.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-008681 |  | PASS | test_data/TD-TC-008681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-008670 |  | PASS | test_data/TD-TC-008670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-008671 |  | PASS | step 1: test_data/TD-TC-008671.step1.sv-recharge.json; step 2: test_data/TD-TC-008671.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-008685 |  | PASS | test_data/TD-TC-008685.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL | business_scenario | request | TC-008676 |  | PASS | test_data/TD-TC-008676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL | business_scenario | request | TC-008677 |  | PASS | step 1: test_data/TD-TC-008677.step1.sv-recharge.json; step 2: test_data/TD-TC-008677.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL | business_scenario | request | TC-008678 |  | PASS | test_data/TD-TC-008678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008661 |  | PASS | test_data/TD-TC-008661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008662 |  | PASS | step 1: test_data/TD-TC-008662.step1.sv-replace-card.json; step 2: test_data/TD-TC-008662.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008663 |  | PASS | test_data/TD-TC-008663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-008667 |  | PASS | test_data/TD-TC-008667.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-008668 |  | PASS | step 1: test_data/TD-TC-008668.step1.sv-replace-card.json; step 2: test_data/TD-TC-008668.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-008669 |  | PASS | test_data/TD-TC-008669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-008658 |  | PASS | test_data/TD-TC-008658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-008659 |  | PASS | step 1: test_data/TD-TC-008659.step1.sv-replace-card.json; step 2: test_data/TD-TC-008659.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-008684 |  | PASS | test_data/TD-TC-008684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-008664 |  | PASS | test_data/TD-TC-008664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-008665 |  | PASS | step 1: test_data/TD-TC-008665.step1.sv-replace-card.json; step 2: test_data/TD-TC-008665.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-008666 |  | PASS | test_data/TD-TC-008666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-008683 |  | PASS | test_data/TD-TC-008683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-05FA33CA | BUYPASS ATL105 NetSpend Stored Value | TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-05FA33CA — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 NetSpend Stored Value
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008502** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008502.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008504** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008504.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008505** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008505.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008506** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008506.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008508** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008508.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008509** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008509.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008513** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008513.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008514** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008514.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008515** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008515.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008516** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008516.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008516.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008516.step2.cancellation.json`
  - **TC-008517** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008517.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008517.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008517.step2.completion.json`
  - **TC-008518** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008518.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008518.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008518.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008518.step3.reversal.json`
  - **TC-008519** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008519.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008519.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008519.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008519.step3.timeout-reversal.json`
  - **TC-008520** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008520.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008520.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008520.step2.completion.json`
  - **TC-008521** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008521.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008521.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008521.step2.completion.json`
  - **TC-008522** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008522.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008522.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-008522.step2.split-tender.json`
  - **TC-008523** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008523.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008523.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008523.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-008523.step3.cancellation.json`
  - **TC-008524** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008524.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008524.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008524.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008524.step3.totals.json`
  - **TC-008525** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008525.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008525.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008525.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008525.step3.totals.json`
  - **TC-008526** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008526.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008526.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008526.step2.totals.json`
  - **TC-008528** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008528.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008528.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008528.step2.completion.json`
  - **TC-008529** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008529.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008530** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008530.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008532** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe — TC-008532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008532.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008565** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008565.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008567** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008567.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008568** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008568.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008569** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008569.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008571** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008571.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008572** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008572.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008576** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008576.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008577** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008577.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008578** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008578.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008579** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008579.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008580** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008580.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008580.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008580.step2.cancellation.json`
  - **TC-008581** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008581.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008581.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008581.step2.completion.json`
  - **TC-008582** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008582.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008582.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008582.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008582.step3.reversal.json`
  - **TC-008583** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008583.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008583.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008583.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008583.step3.timeout-reversal.json`
  - **TC-008584** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008584.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008584.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008584.step2.completion.json`
  - **TC-008585** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008585.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008585.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008585.step2.completion.json`
  - **TC-008586** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008586.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008586.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-008586.step2.split-tender.json`
  - **TC-008587** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008587.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008587.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008587.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-008587.step3.cancellation.json`
  - **TC-008588** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008588.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008588.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008588.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008588.step3.totals.json`
  - **TC-008589** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008589.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008589.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008589.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008589.step3.totals.json`
  - **TC-008590** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008590.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008590.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008590.step2.totals.json`
  - **TC-008592** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008592.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008592.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008592.step2.completion.json`
  - **TC-008593** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008593.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008594** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008594.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008596** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008596.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008682** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-008682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008682.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 128` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008465** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008465.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008467** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008467.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008468** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008468.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008469** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008469.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008471** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008471.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008472** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008472.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008476** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008476.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008477** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008477.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008478** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008478.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008479** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008479.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008480** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008480.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008481** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008481.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008482** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008482.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008482.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008482.step2.cancellation.json`
  - **TC-008483** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008483.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008483.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008483.step2.completion.json`
  - **TC-008484** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008484.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008484.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008484.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008484.step3.reversal.json`
  - **TC-008485** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008485.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008485.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008485.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008485.step3.timeout-reversal.json`
  - **TC-008486** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008486.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008486.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008486.step2.completion.json`
  - **TC-008487** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008487.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008487.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008487.step2.completion.json`
  - **TC-008488** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008488.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008488.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-008488.step2.split-tender.json`
  - **TC-008489** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008489.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008489.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008489.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-008489.step3.cancellation.json`
  - **TC-008490** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008490.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008490.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008490.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008490.step3.totals.json`
  - **TC-008491** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008491.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008491.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008491.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008491.step3.totals.json`
  - **TC-008492** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008492.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008492.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008492.step2.totals.json`
  - **TC-008494** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008494.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008494.step2.completion.json`
  - **TC-008496** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008496.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008498** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008498.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008499** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008499.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008500** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008500.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008501** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe — TC-008501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008501.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008533** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008533.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008535** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008535.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008536** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008536.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008537** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008537.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008539** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008539.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008540** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008540.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008544** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008544.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008545** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008545.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008546** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008546.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008547** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008547.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008548** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008548.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008548.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008548.step2.cancellation.json`
  - **TC-008549** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008549.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008549.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008549.step2.completion.json`
  - **TC-008550** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008550.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008550.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008550.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008550.step3.reversal.json`
  - **TC-008551** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008551.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008551.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008551.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008551.step3.timeout-reversal.json`
  - **TC-008552** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008552.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008552.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008552.step2.completion.json`
  - **TC-008553** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008553.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008553.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008553.step2.completion.json`
  - **TC-008554** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008554.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008554.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-008554.step2.split-tender.json`
  - **TC-008555** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008555.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008555.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008555.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-008555.step3.cancellation.json`
  - **TC-008556** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008556.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008556.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-008556.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008556.step3.totals.json`
  - **TC-008557** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008557.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008557.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008557.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008557.step3.totals.json`
  - **TC-008558** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008558.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008558.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008558.step2.totals.json`
  - **TC-008560** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008560.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008560.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008560.step2.completion.json`
  - **TC-008561** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008561.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008562** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008562.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008564** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed — TC-008564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008564.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008613** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-008613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008613.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008614** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-008614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008614.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-008614.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008614.step2.totals.json`
  - **TC-008615** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-008615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008615.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008619** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-008619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008619.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008620** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-008620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008620.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-008620.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008620.step2.totals.json`
  - **TC-008621** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-008621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008610** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe — TC-008610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008610.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008611** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe — TC-008611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008611.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-008611.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008611.step2.totals.json`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008616** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed — TC-008616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008616.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008617** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed — TC-008617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008617.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-008617.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008617.step2.totals.json`
  - **TC-008618** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed — TC-008618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008618.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008431** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008431.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008432** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008432.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008433** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008433.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008433.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008433.step2.reversal.json`
  - **TC-008434** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008434.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008434.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008434.step2.timeout-reversal.json`
  - **TC-008435** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008435.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008435.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008435.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008435.step3.purchase.json`
  - **TC-008436** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008436.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008436.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008436.step2.timeout-reversal.json`
  - **TC-008437** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008437.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008437.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008437.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008437.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008437.step4.timeout-reversal.json`
  - **TC-008438** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008438.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008438.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008438.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008438.step3.totals.json`
  - **TC-008439** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008439.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008439.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008439.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008439.step3.totals.json`
  - **TC-008440** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008440.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008440.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008440.step2.totals.json`
  - **TC-008442** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-008442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008442.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008454** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008454.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008455** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008455.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008456** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008456.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008456.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008456.step2.reversal.json`
  - **TC-008457** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008457.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008457.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008457.step2.timeout-reversal.json`
  - **TC-008458** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008458.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008458.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008458.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008458.step3.purchase.json`
  - **TC-008459** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008459.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008459.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008459.step2.timeout-reversal.json`
  - **TC-008460** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008460.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008460.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008460.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008460.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008460.step4.timeout-reversal.json`
  - **TC-008461** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008461.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008461.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008461.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008461.step3.totals.json`
  - **TC-008462** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008462.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008462.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008462.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008462.step3.totals.json`
  - **TC-008463** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008463.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008463.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008463.step2.totals.json`
  - **TC-008464** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-008464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008464.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008420** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008420.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008421** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008421.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008422** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008422.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008422.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008422.step2.reversal.json`
  - **TC-008423** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008423.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008423.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008423.step2.timeout-reversal.json`
  - **TC-008424** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008424.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008424.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008424.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008424.step3.purchase.json`
  - **TC-008425** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008425.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008425.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008425.step2.timeout-reversal.json`
  - **TC-008426** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008426.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008426.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008426.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008426.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008426.step4.timeout-reversal.json`
  - **TC-008427** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008427.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008427.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008427.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008427.step3.totals.json`
  - **TC-008428** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008428.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008428.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008428.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008428.step3.totals.json`
  - **TC-008429** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe — TC-008429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008429.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008429.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008429.step2.totals.json`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008443** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008443.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008444** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008444.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008445** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008445.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008445.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008445.step2.reversal.json`
  - **TC-008446** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008446.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008446.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008446.step2.timeout-reversal.json`
  - **TC-008447** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008447.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008447.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008447.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008447.step3.purchase.json`
  - **TC-008448** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008448.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008448.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008448.step2.timeout-reversal.json`
  - **TC-008449** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008449.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008449.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008449.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008449.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008449.step4.timeout-reversal.json`
  - **TC-008450** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008450.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008450.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008450.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008450.step3.totals.json`
  - **TC-008451** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008451.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008451.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008451.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008451.step3.totals.json`
  - **TC-008452** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008452.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008452.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008452.step2.totals.json`
  - **TC-008453** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed — TC-008453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008453.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008601** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-008601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008601.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008602** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-008602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008602.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008602.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008602.step2.totals.json`
  - **TC-008603** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-008603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008603.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008607** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-008607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008607.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008608** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-008608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008608.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008608.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008608.step2.totals.json`
  - **TC-008609** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-008609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008597** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe — TC-008597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008597.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008598** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe — TC-008598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008598.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008598.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008598.step2.totals.json`
  - **TC-008600** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe — TC-008600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008600.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008600.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008600.step2.void-return.json`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008604** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed — TC-008604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008604.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008605** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed — TC-008605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008605.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008605.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008605.step2.totals.json`
  - **TC-008606** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed — TC-008606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008606.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008625** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe — TC-008625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008625.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008626** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe — TC-008626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008626.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-008626.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008626.step2.totals.json`
  - **TC-008627** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe — TC-008627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008627.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008631** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device — TC-008631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008631.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008632** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device — TC-008632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008632.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-008632.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008632.step2.totals.json`
  - **TC-008633** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device — TC-008633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008633.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008622** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe — TC-008622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008622.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008623** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe — TC-008623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008623.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-008623.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008623.step2.totals.json`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008628** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed — TC-008628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008628.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008629** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed — TC-008629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008629.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-008629.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008629.step2.totals.json`
  - **TC-008630** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed — TC-008630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008630.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008649** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe — TC-008649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008649.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008650** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe — TC-008650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008650.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-008650.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008650.step2.totals.json`
  - **TC-008651** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe — TC-008651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008651.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008655** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-008655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008655.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008656** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-008656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008656.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-008656.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008656.step2.totals.json`
  - **TC-008657** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-008657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008657.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008646** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe — TC-008646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008646.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008647** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe — TC-008647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008647.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-008647.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008647.step2.totals.json`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008652** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed — TC-008652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008652.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008653** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed — TC-008653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008653.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-008653.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008653.step2.totals.json`
  - **TC-008654** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed — TC-008654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008654.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008637** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe — TC-008637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008637.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008638** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe — TC-008638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008638.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-008638.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008638.step2.totals.json`
  - **TC-008639** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe — TC-008639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008639.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008643** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device — TC-008643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008643.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008644** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device — TC-008644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008644.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-008644.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008644.step2.totals.json`
  - **TC-008645** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device — TC-008645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008645.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008634** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe — TC-008634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008634.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008635** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe — TC-008635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008635.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-008635.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008635.step2.totals.json`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008640** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed — TC-008640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008640.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008641** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed — TC-008641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008641.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-008641.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008641.step2.totals.json`
  - **TC-008642** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed — TC-008642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008642.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008673** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe — TC-008673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008673.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008674** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe — TC-008674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008674.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-008674.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008674.step2.totals.json`
  - **TC-008675** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe — TC-008675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008675.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008679** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-008679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008679.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008680** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-008680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008680.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-008680.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008680.step2.totals.json`
  - **TC-008681** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-008681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008681.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008670** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe — TC-008670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008670.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008671** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe — TC-008671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008671.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-008671.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008671.step2.totals.json`
  - **TC-008685** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe — TC-008685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008685.json` — 3 segments, 20 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008676** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed — TC-008676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008676.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008677** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed — TC-008677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008677.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-008677.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008677.step2.totals.json`
  - **TC-008678** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed — TC-008678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008678.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008661** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe — TC-008661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008661.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008662** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe — TC-008662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008662.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-008662.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008662.step2.totals.json`
  - **TC-008663** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe — TC-008663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008663.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008667** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device — TC-008667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008667.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008668** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device — TC-008668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008668.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-008668.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008668.step2.totals.json`
  - **TC-008669** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device — TC-008669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008669.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008658** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe — TC-008658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008658.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008659** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe — TC-008659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008659.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-008659.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008659.step2.totals.json`
  - **TC-008684** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe — TC-008684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008684.json` — 3 segments, 21 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008664** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed — TC-008664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008664.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008665** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed — TC-008665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008665.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-008665.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008665.step2.totals.json`
  - **TC-008666** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed — TC-008666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008666.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-008683** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed — TC-008683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008683.json` — 3 segments, 22 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 077` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@MCC_6051** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@MCC_6211** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-NETSPEND-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 NetSpend Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
