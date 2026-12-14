# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-3a843de920` · Filter `full-atl105` · Selection `{"network": ["A_TODA_HORA_BANCO_POPULAR"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:08:42.984802+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:08:44.745863+00:00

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
| Total scenarios / test cases | 87 / 183 |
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
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012468 |  | PASS | test_data/TD-TC-012468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012469 |  | PASS | test_data/TD-TC-012469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012470 |  | PASS | test_data/TD-TC-012470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012471 |  | PASS | test_data/TD-TC-012471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012472 |  | PASS | step 1: test_data/TD-TC-012472.step1.auth-only.json; step 2: test_data/TD-TC-012472.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012473 |  | PASS | step 1: test_data/TD-TC-012473.step1.auth-only.json; step 2: test_data/TD-TC-012473.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012474 |  | PASS | step 1: test_data/TD-TC-012474.step1.auth-only.json; step 2: test_data/TD-TC-012474.step2.completion.json; step 3: test_data/TD-TC-012474.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012475 |  | PASS | step 1: test_data/TD-TC-012475.step1.auth-only.json; step 2: test_data/TD-TC-012475.step2.completion.json; step 3: test_data/TD-TC-012475.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012476 |  | PASS | step 1: test_data/TD-TC-012476.step1.auth-only.json; step 2: test_data/TD-TC-012476.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012477 |  | PASS | step 1: test_data/TD-TC-012477.step1.auth-only.json; step 2: test_data/TD-TC-012477.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012478 |  | PASS | step 1: test_data/TD-TC-012478.step1.auth-only.json; step 2: test_data/TD-TC-012478.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012479 |  | PASS | step 1: test_data/TD-TC-012479.step1.auth-only.json; step 2: test_data/TD-TC-012479.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012480 |  | PASS | step 1: test_data/TD-TC-012480.step1.auth-only.json; step 2: test_data/TD-TC-012480.step2.cancellation.json; step 3: test_data/TD-TC-012480.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012481 |  | PASS | step 1: test_data/TD-TC-012481.step1.auth-only.json; step 2: test_data/TD-TC-012481.step2.cancellation.json; step 3: test_data/TD-TC-012481.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012482 |  | PASS | step 1: test_data/TD-TC-012482.step1.auth-only.json; step 2: test_data/TD-TC-012482.step2.completion.json; step 3: test_data/TD-TC-012482.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012483 |  | PASS | step 1: test_data/TD-TC-012483.step1.auth-only.json; step 2: test_data/TD-TC-012483.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012484 |  | PASS | step 1: test_data/TD-TC-012484.step1.auth-only.json; step 2: test_data/TD-TC-012484.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012485 |  | PASS | test_data/TD-TC-012485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012486 |  | PASS | test_data/TD-TC-012486.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012487 |  | PASS | test_data/TD-TC-012487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012488 |  | PASS | test_data/TD-TC-012488.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012489 |  | PASS | test_data/TD-TC-012489.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012490 |  | PASS | step 1: test_data/TD-TC-012490.step1.auth-only.json; step 2: test_data/TD-TC-012490.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012491 |  | PASS | step 1: test_data/TD-TC-012491.step1.auth-only.json; step 2: test_data/TD-TC-012491.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012492 |  | PASS | step 1: test_data/TD-TC-012492.step1.auth-only.json; step 2: test_data/TD-TC-012492.step2.completion.json; step 3: test_data/TD-TC-012492.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012493 |  | PASS | step 1: test_data/TD-TC-012493.step1.auth-only.json; step 2: test_data/TD-TC-012493.step2.completion.json; step 3: test_data/TD-TC-012493.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012494 |  | PASS | step 1: test_data/TD-TC-012494.step1.auth-only.json; step 2: test_data/TD-TC-012494.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012495 |  | PASS | step 1: test_data/TD-TC-012495.step1.auth-only.json; step 2: test_data/TD-TC-012495.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012496 |  | PASS | step 1: test_data/TD-TC-012496.step1.auth-only.json; step 2: test_data/TD-TC-012496.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012497 |  | PASS | step 1: test_data/TD-TC-012497.step1.auth-only.json; step 2: test_data/TD-TC-012497.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012498 |  | PASS | step 1: test_data/TD-TC-012498.step1.auth-only.json; step 2: test_data/TD-TC-012498.step2.cancellation.json; step 3: test_data/TD-TC-012498.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012499 |  | PASS | step 1: test_data/TD-TC-012499.step1.auth-only.json; step 2: test_data/TD-TC-012499.step2.cancellation.json; step 3: test_data/TD-TC-012499.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012500 |  | PASS | step 1: test_data/TD-TC-012500.step1.auth-only.json; step 2: test_data/TD-TC-012500.step2.completion.json; step 3: test_data/TD-TC-012500.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012501 |  | PASS | step 1: test_data/TD-TC-012501.step1.auth-only.json; step 2: test_data/TD-TC-012501.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012502 |  | PASS | step 1: test_data/TD-TC-012502.step1.auth-only.json; step 2: test_data/TD-TC-012502.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012503 |  | PASS | test_data/TD-TC-012503.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-012540 |  | PASS | test_data/TD-TC-012540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012450 |  | PASS | test_data/TD-TC-012450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012451 |  | PASS | test_data/TD-TC-012451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012452 |  | PASS | test_data/TD-TC-012452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012453 |  | PASS | test_data/TD-TC-012453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012454 |  | PASS | step 1: test_data/TD-TC-012454.step1.auth-only.json; step 2: test_data/TD-TC-012454.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012455 |  | PASS | step 1: test_data/TD-TC-012455.step1.auth-only.json; step 2: test_data/TD-TC-012455.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012456 |  | PASS | step 1: test_data/TD-TC-012456.step1.auth-only.json; step 2: test_data/TD-TC-012456.step2.completion.json; step 3: test_data/TD-TC-012456.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012457 |  | PASS | step 1: test_data/TD-TC-012457.step1.auth-only.json; step 2: test_data/TD-TC-012457.step2.completion.json; step 3: test_data/TD-TC-012457.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012458 |  | PASS | step 1: test_data/TD-TC-012458.step1.auth-only.json; step 2: test_data/TD-TC-012458.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012459 |  | PASS | step 1: test_data/TD-TC-012459.step1.auth-only.json; step 2: test_data/TD-TC-012459.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012460 |  | PASS | step 1: test_data/TD-TC-012460.step1.auth-only.json; step 2: test_data/TD-TC-012460.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012461 |  | PASS | step 1: test_data/TD-TC-012461.step1.auth-only.json; step 2: test_data/TD-TC-012461.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012462 |  | PASS | step 1: test_data/TD-TC-012462.step1.auth-only.json; step 2: test_data/TD-TC-012462.step2.cancellation.json; step 3: test_data/TD-TC-012462.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012463 |  | PASS | step 1: test_data/TD-TC-012463.step1.auth-only.json; step 2: test_data/TD-TC-012463.step2.cancellation.json; step 3: test_data/TD-TC-012463.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012464 |  | PASS | step 1: test_data/TD-TC-012464.step1.auth-only.json; step 2: test_data/TD-TC-012464.step2.completion.json; step 3: test_data/TD-TC-012464.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012465 |  | PASS | step 1: test_data/TD-TC-012465.step1.auth-only.json; step 2: test_data/TD-TC-012465.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012466 |  | PASS | step 1: test_data/TD-TC-012466.step1.auth-only.json; step 2: test_data/TD-TC-012466.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012542 |  | PASS | test_data/TD-TC-012542.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-012543 |  | PASS | test_data/TD-TC-012543.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012530 |  | PASS | test_data/TD-TC-012530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012531 |  | PASS | test_data/TD-TC-012531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012532 |  | PASS | test_data/TD-TC-012532.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012533 |  | PASS | step 1: test_data/TD-TC-012533.step1.balance-inquiry.json; step 2: test_data/TD-TC-012533.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012534 |  | PASS | test_data/TD-TC-012534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012535 |  | PASS | test_data/TD-TC-012535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012536 |  | PASS | test_data/TD-TC-012536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012537 |  | PASS | test_data/TD-TC-012537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012538 |  | PASS | step 1: test_data/TD-TC-012538.step1.balance-inquiry.json; step 2: test_data/TD-TC-012538.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012539 |  | PASS | test_data/TD-TC-012539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012525 |  | PASS | test_data/TD-TC-012525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012526 |  | PASS | test_data/TD-TC-012526.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012527 |  | PASS | test_data/TD-TC-012527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012528 |  | PASS | step 1: test_data/TD-TC-012528.step1.balance-inquiry.json; step 2: test_data/TD-TC-012528.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012371 |  | PASS | test_data/TD-TC-012371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012372 |  | PASS | test_data/TD-TC-012372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012373 |  | PASS | test_data/TD-TC-012373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012375 |  | PASS | test_data/TD-TC-012375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012376 |  | PASS | test_data/TD-TC-012376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012377 |  | PASS | test_data/TD-TC-012377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012378 |  | PASS | test_data/TD-TC-012378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012379 |  | PASS | test_data/TD-TC-012379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012381 |  | PASS | test_data/TD-TC-012381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012382 |  | PASS | test_data/TD-TC-012382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012389 |  | PASS | test_data/TD-TC-012389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012390 |  | PASS | test_data/TD-TC-012390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012391 |  | PASS | test_data/TD-TC-012391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012392 |  | PASS | test_data/TD-TC-012392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012393 |  | PASS | step 1: test_data/TD-TC-012393.step1.purchase.json; step 2: test_data/TD-TC-012393.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012394 |  | PASS | step 1: test_data/TD-TC-012394.step1.purchase.json; step 2: test_data/TD-TC-012394.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012395 |  | PASS | step 1: test_data/TD-TC-012395.step1.purchase.json; step 2: test_data/TD-TC-012395.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012396 |  | PASS | step 1: test_data/TD-TC-012396.step1.purchase.json; step 2: test_data/TD-TC-012396.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012397 |  | PASS | step 1: test_data/TD-TC-012397.step1.purchase.json; step 2: test_data/TD-TC-012397.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012398 |  | PASS | step 1: test_data/TD-TC-012398.step1.purchase.json; step 2: test_data/TD-TC-012398.step2.timeout-reversal.json; step 3: test_data/TD-TC-012398.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012399 |  | PASS | step 1: test_data/TD-TC-012399.step1.purchase.json; step 2: test_data/TD-TC-012399.step2.timeout-reversal.json; step 3: test_data/TD-TC-012399.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012400 |  | PASS | step 1: test_data/TD-TC-012400.step1.purchase.json; step 2: test_data/TD-TC-012400.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012401 |  | PASS | step 1: test_data/TD-TC-012401.step1.purchase.json; step 2: test_data/TD-TC-012401.step2.timeout-reversal.json; step 3: test_data/TD-TC-012401.step3.timeout-reversal.json; step 4: test_data/TD-TC-012401.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012402 |  | PASS | step 1: test_data/TD-TC-012402.step1.purchase.json; step 2: test_data/TD-TC-012402.step2.reversal.json; step 3: test_data/TD-TC-012402.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012403 |  | PASS | step 1: test_data/TD-TC-012403.step1.purchase.json; step 2: test_data/TD-TC-012403.step2.timeout-reversal.json; step 3: test_data/TD-TC-012403.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012404 |  | PASS | step 1: test_data/TD-TC-012404.step1.purchase.json; step 2: test_data/TD-TC-012404.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012406 |  | PASS | test_data/TD-TC-012406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012407 |  | PASS | test_data/TD-TC-012407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012409 |  | PASS | test_data/TD-TC-012409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012410 |  | PASS | test_data/TD-TC-012410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012411 |  | PASS | test_data/TD-TC-012411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012412 |  | PASS | test_data/TD-TC-012412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012414 |  | PASS | test_data/TD-TC-012414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012415 |  | PASS | test_data/TD-TC-012415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012416 |  | PASS | test_data/TD-TC-012416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012417 |  | PASS | test_data/TD-TC-012417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012418 |  | PASS | test_data/TD-TC-012418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012420 |  | PASS | test_data/TD-TC-012420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012421 |  | PASS | test_data/TD-TC-012421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012428 |  | PASS | test_data/TD-TC-012428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012429 |  | PASS | test_data/TD-TC-012429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012430 |  | PASS | test_data/TD-TC-012430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012431 |  | PASS | test_data/TD-TC-012431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012432 |  | PASS | test_data/TD-TC-012432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012433 |  | PASS | step 1: test_data/TD-TC-012433.step1.purchase.json; step 2: test_data/TD-TC-012433.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012434 |  | PASS | step 1: test_data/TD-TC-012434.step1.purchase.json; step 2: test_data/TD-TC-012434.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012435 |  | PASS | step 1: test_data/TD-TC-012435.step1.purchase.json; step 2: test_data/TD-TC-012435.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012436 |  | PASS | step 1: test_data/TD-TC-012436.step1.purchase.json; step 2: test_data/TD-TC-012436.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012437 |  | PASS | step 1: test_data/TD-TC-012437.step1.purchase.json; step 2: test_data/TD-TC-012437.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012438 |  | PASS | step 1: test_data/TD-TC-012438.step1.purchase.json; step 2: test_data/TD-TC-012438.step2.timeout-reversal.json; step 3: test_data/TD-TC-012438.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012439 |  | PASS | step 1: test_data/TD-TC-012439.step1.purchase.json; step 2: test_data/TD-TC-012439.step2.timeout-reversal.json; step 3: test_data/TD-TC-012439.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012440 |  | PASS | step 1: test_data/TD-TC-012440.step1.purchase.json; step 2: test_data/TD-TC-012440.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012441 |  | PASS | step 1: test_data/TD-TC-012441.step1.purchase.json; step 2: test_data/TD-TC-012441.step2.timeout-reversal.json; step 3: test_data/TD-TC-012441.step3.timeout-reversal.json; step 4: test_data/TD-TC-012441.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012442 |  | PASS | step 1: test_data/TD-TC-012442.step1.purchase.json; step 2: test_data/TD-TC-012442.step2.reversal.json; step 3: test_data/TD-TC-012442.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012443 |  | PASS | step 1: test_data/TD-TC-012443.step1.purchase.json; step 2: test_data/TD-TC-012443.step2.timeout-reversal.json; step 3: test_data/TD-TC-012443.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012444 |  | PASS | step 1: test_data/TD-TC-012444.step1.purchase.json; step 2: test_data/TD-TC-012444.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012446 |  | PASS | test_data/TD-TC-012446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012447 |  | PASS | test_data/TD-TC-012447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012449 |  | PASS | test_data/TD-TC-012449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012326 |  | PASS | test_data/TD-TC-012326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012327 |  | PASS | test_data/TD-TC-012327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012328 |  | PASS | test_data/TD-TC-012328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012330 |  | PASS | test_data/TD-TC-012330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012331 |  | PASS | test_data/TD-TC-012331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012332 |  | PASS | test_data/TD-TC-012332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012333 |  | PASS | test_data/TD-TC-012333.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012334 |  | PASS | test_data/TD-TC-012334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012336 |  | PASS | test_data/TD-TC-012336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012337 |  | PASS | test_data/TD-TC-012337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012344 |  | PASS | test_data/TD-TC-012344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012345 |  | PASS | test_data/TD-TC-012345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012346 |  | PASS | test_data/TD-TC-012346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012347 |  | PASS | test_data/TD-TC-012347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012348 |  | PASS | test_data/TD-TC-012348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012349 |  | PASS | test_data/TD-TC-012349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012350 |  | PASS | test_data/TD-TC-012350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012351 |  | PASS | step 1: test_data/TD-TC-012351.step1.purchase.json; step 2: test_data/TD-TC-012351.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012352 |  | PASS | step 1: test_data/TD-TC-012352.step1.purchase.json; step 2: test_data/TD-TC-012352.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012353 |  | PASS | step 1: test_data/TD-TC-012353.step1.purchase.json; step 2: test_data/TD-TC-012353.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012354 |  | PASS | step 1: test_data/TD-TC-012354.step1.purchase.json; step 2: test_data/TD-TC-012354.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012355 |  | PASS | step 1: test_data/TD-TC-012355.step1.purchase.json; step 2: test_data/TD-TC-012355.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012356 |  | PASS | step 1: test_data/TD-TC-012356.step1.purchase.json; step 2: test_data/TD-TC-012356.step2.timeout-reversal.json; step 3: test_data/TD-TC-012356.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012357 |  | PASS | step 1: test_data/TD-TC-012357.step1.purchase.json; step 2: test_data/TD-TC-012357.step2.timeout-reversal.json; step 3: test_data/TD-TC-012357.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012358 |  | PASS | step 1: test_data/TD-TC-012358.step1.purchase.json; step 2: test_data/TD-TC-012358.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012359 |  | PASS | step 1: test_data/TD-TC-012359.step1.purchase.json; step 2: test_data/TD-TC-012359.step2.timeout-reversal.json; step 3: test_data/TD-TC-012359.step3.timeout-reversal.json; step 4: test_data/TD-TC-012359.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012360 |  | PASS | step 1: test_data/TD-TC-012360.step1.purchase.json; step 2: test_data/TD-TC-012360.step2.reversal.json; step 3: test_data/TD-TC-012360.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012361 |  | PASS | step 1: test_data/TD-TC-012361.step1.purchase.json; step 2: test_data/TD-TC-012361.step2.timeout-reversal.json; step 3: test_data/TD-TC-012361.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012362 |  | PASS | step 1: test_data/TD-TC-012362.step1.purchase.json; step 2: test_data/TD-TC-012362.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012365 |  | PASS | test_data/TD-TC-012365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012367 |  | PASS | test_data/TD-TC-012367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012368 |  | PASS | test_data/TD-TC-012368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012369 |  | PASS | test_data/TD-TC-012369.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012370 |  | PASS | test_data/TD-TC-012370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012511 |  | PASS | test_data/TD-TC-012511.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012512 |  | PASS | test_data/TD-TC-012512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012513 |  | PASS | test_data/TD-TC-012513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012514 |  | PASS | step 1: test_data/TD-TC-012514.step1.return.json; step 2: test_data/TD-TC-012514.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012515 |  | PASS | step 1: test_data/TD-TC-012515.step1.return.json; step 2: test_data/TD-TC-012515.step2.void-return.json; step 3: test_data/TD-TC-012515.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012516 |  | PASS | step 1: test_data/TD-TC-012516.step1.return.json; step 2: test_data/TD-TC-012516.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012517 |  | PASS | test_data/TD-TC-012517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012518 |  | PASS | test_data/TD-TC-012518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012519 |  | PASS | test_data/TD-TC-012519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012520 |  | PASS | test_data/TD-TC-012520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012521 |  | PASS | step 1: test_data/TD-TC-012521.step1.return.json; step 2: test_data/TD-TC-012521.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012522 |  | PASS | step 1: test_data/TD-TC-012522.step1.return.json; step 2: test_data/TD-TC-012522.step2.void-return.json; step 3: test_data/TD-TC-012522.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012523 |  | PASS | step 1: test_data/TD-TC-012523.step1.return.json; step 2: test_data/TD-TC-012523.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012524 |  | PASS | test_data/TD-TC-012524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012504 |  | PASS | test_data/TD-TC-012504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012505 |  | PASS | test_data/TD-TC-012505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012506 |  | PASS | test_data/TD-TC-012506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012507 |  | PASS | step 1: test_data/TD-TC-012507.step1.return.json; step 2: test_data/TD-TC-012507.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012508 |  | PASS | step 1: test_data/TD-TC-012508.step1.return.json; step 2: test_data/TD-TC-012508.step2.void-return.json; step 3: test_data/TD-TC-012508.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012509 |  | PASS | step 1: test_data/TD-TC-012509.step1.return.json; step 2: test_data/TD-TC-012509.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CD625EFC | BUYPASS ATL105 A Toda Hora Banco Popular Debit | TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-CD625EFC — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 A Toda Hora Banco Popular Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012468** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012468.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012469** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012469.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012470** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012470.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012471** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012471.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012472** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012472.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012472.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012472.step2.cancellation.json`
  - **TC-012473** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012473.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012473.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012473.step2.completion.json`
  - **TC-012474** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012474.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012474.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012474.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012474.step3.reversal.json`
  - **TC-012475** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012475.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012475.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012475.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012475.step3.timeout-reversal.json`
  - **TC-012476** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012476.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012476.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012476.step2.completion.json`
  - **TC-012477** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012477.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012477.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012477.step2.completion.json`
  - **TC-012478** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012478.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012478.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012478.step2.cancellation.json`
  - **TC-012479** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012479.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012479.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-012479.step2.split-tender.json`
  - **TC-012480** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012480.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012480.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012480.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-012480.step3.cancellation.json`
  - **TC-012481** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012481.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012481.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012481.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012481.step3.totals.json`
  - **TC-012482** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012482.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012482.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012482.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012482.step3.totals.json`
  - **TC-012483** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012483.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012483.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012483.step2.totals.json`
  - **TC-012484** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012484.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012484.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012484.step2.completion.json`
  - **TC-012485** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe — TC-012485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012485.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012486** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012486.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012487** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012487.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012488** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012488.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012489** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012489.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012490** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012490.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012490.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012490.step2.cancellation.json`
  - **TC-012491** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012491.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012491.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012491.step2.completion.json`
  - **TC-012492** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012492.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012492.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012492.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012492.step3.reversal.json`
  - **TC-012493** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012493.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012493.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012493.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012493.step3.timeout-reversal.json`
  - **TC-012494** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012494.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012494.step2.completion.json`
  - **TC-012495** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012495.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012495.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012495.step2.completion.json`
  - **TC-012496** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012496.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012496.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012496.step2.cancellation.json`
  - **TC-012497** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012497.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012497.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-012497.step2.split-tender.json`
  - **TC-012498** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012498.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012498.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012498.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-012498.step3.cancellation.json`
  - **TC-012499** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012499.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012499.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012499.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012499.step3.totals.json`
  - **TC-012500** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012500.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012500.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012500.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012500.step3.totals.json`
  - **TC-012501** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012501.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012501.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012501.step2.totals.json`
  - **TC-012502** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012502.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012502.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012502.step2.completion.json`
  - **TC-012503** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012503.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012540** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device — TC-012540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012540.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012450** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012450.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012451** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012451.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012452** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012452.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012453** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012453.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012454** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012454.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012454.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012454.step2.cancellation.json`
  - **TC-012455** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012455.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012455.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012455.step2.completion.json`
  - **TC-012456** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012456.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012456.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012456.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-012456.step3.reversal.json`
  - **TC-012457** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012457.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012457.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012457.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012457.step3.timeout-reversal.json`
  - **TC-012458** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012458.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012458.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012458.step2.completion.json`
  - **TC-012459** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012459.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012459.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012459.step2.completion.json`
  - **TC-012460** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012460.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012460.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012460.step2.cancellation.json`
  - **TC-012461** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012461.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012461.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-012461.step2.split-tender.json`
  - **TC-012462** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012462.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012462.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012462.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-012462.step3.cancellation.json`
  - **TC-012463** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012463.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012463.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-012463.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012463.step3.totals.json`
  - **TC-012464** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012464.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012464.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012464.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012464.step3.totals.json`
  - **TC-012465** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012465.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012465.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012465.step2.totals.json`
  - **TC-012466** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012466.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-012466.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-012466.step2.completion.json`
  - **TC-012542** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012542.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-012543** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe — TC-012543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012543.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012530** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe — TC-012530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012530.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012531** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe — TC-012531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012531.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012532** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe — TC-012532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012532.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012533** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe — TC-012533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012533.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012533.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012533.step2.totals.json`
  - **TC-012534** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe — TC-012534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012534.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012535** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-012535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012535.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012536** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-012536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012536.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012537** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-012537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012537.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012538** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-012538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012538.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012538.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012538.step2.totals.json`
  - **TC-012539** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-012539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012539.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012525** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe — TC-012525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012525.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012526** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe — TC-012526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012526.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012527** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe — TC-012527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012527.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012528** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe — TC-012528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012528.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012528.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012528.step2.totals.json`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012371** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012371.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012372** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012372.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012373** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012373.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012375** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012375.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012376** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012376.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012377** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012377.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012378** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012378.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012379** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012379.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012381** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012381.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012382** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012382.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012389** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012389.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012390** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012390.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012391** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012391.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012392** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012392.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012393** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012393.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012393.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012393.step2.reversal.json`
  - **TC-012394** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012394.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012394.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012394.step2.timeout-reversal.json`
  - **TC-012395** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012395.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012395.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012395.step2.void.json`
  - **TC-012396** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012396.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012396.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012396.step2.timeout-reversal.json`
  - **TC-012397** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012397.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012397.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012397.step2.split-tender.json`
  - **TC-012398** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012398.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012398.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012398.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012398.step3.timeout-reversal.json`
  - **TC-012399** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012399.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012399.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012399.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012399.step3.purchase.json`
  - **TC-012400** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012400.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012400.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012400.step2.timeout-reversal.json`
  - **TC-012401** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012401.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012401.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012401.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012401.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012401.step4.timeout-reversal.json`
  - **TC-012402** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012402.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012402.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012402.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012402.step3.totals.json`
  - **TC-012403** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012403.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012403.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012403.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012403.step3.totals.json`
  - **TC-012404** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012404.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012404.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012404.step2.totals.json`
  - **TC-012406** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012406.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012407** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012407.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012409** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012409.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012410** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012410.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012411** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012411.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012412** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012412.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012414** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012414.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012415** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012415.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012416** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012416.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012417** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012417.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012418** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012418.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012420** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012420.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012421** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012421.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012428** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012428.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012429** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012429.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012430** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012430.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012431** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012431.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012432** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012432.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012433** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012433.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012433.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012433.step2.reversal.json`
  - **TC-012434** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012434.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012434.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012434.step2.timeout-reversal.json`
  - **TC-012435** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012435.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012435.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012435.step2.void.json`
  - **TC-012436** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012436.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012436.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012436.step2.timeout-reversal.json`
  - **TC-012437** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012437.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012437.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012437.step2.split-tender.json`
  - **TC-012438** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012438.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012438.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012438.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012438.step3.timeout-reversal.json`
  - **TC-012439** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012439.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012439.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012439.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012439.step3.purchase.json`
  - **TC-012440** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012440.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012440.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012440.step2.timeout-reversal.json`
  - **TC-012441** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012441.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012441.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012441.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012441.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012441.step4.timeout-reversal.json`
  - **TC-012442** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012442.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012442.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012442.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012442.step3.totals.json`
  - **TC-012443** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012443.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012443.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012443.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012443.step3.totals.json`
  - **TC-012444** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012444.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012444.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012444.step2.totals.json`
  - **TC-012446** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012446.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012447** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012447.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012449** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-012449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012449.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012326** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012326.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012327** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012327.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012328** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012328.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012330** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012330.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012331** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012331.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012332** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012332.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012333** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012333.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012334** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012334.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012336** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012336.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012337** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012337.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012344** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012344.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012345** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012345.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012346** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012346.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012347** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012347.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012348** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012348.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012349** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012349.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012350** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012350.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012351** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012351.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012351.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012351.step2.reversal.json`
  - **TC-012352** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012352.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012352.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012352.step2.timeout-reversal.json`
  - **TC-012353** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012353.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012353.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012353.step2.void.json`
  - **TC-012354** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012354.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012354.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012354.step2.timeout-reversal.json`
  - **TC-012355** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012355.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012355.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012355.step2.split-tender.json`
  - **TC-012356** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012356.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012356.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012356.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012356.step3.timeout-reversal.json`
  - **TC-012357** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012357.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012357.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012357.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012357.step3.purchase.json`
  - **TC-012358** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012358.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012358.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012358.step2.timeout-reversal.json`
  - **TC-012359** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012359.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012359.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012359.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012359.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012359.step4.timeout-reversal.json`
  - **TC-012360** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012360.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012360.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012360.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012360.step3.totals.json`
  - **TC-012361** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012361.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012361.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012361.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012361.step3.totals.json`
  - **TC-012362** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012362.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012362.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012362.step2.totals.json`
  - **TC-012365** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012365.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012367** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012367.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012368** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012368.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012369** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012369.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012370** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe — TC-012370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012370.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012511** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012511.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012512** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012512.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012513** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012514** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012514.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012514.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012514.step2.void-return.json`
  - **TC-012515** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012515.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012515.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012515.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012515.step3.totals.json`
  - **TC-012516** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012516.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012516.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012516.step2.totals.json`
  - **TC-012517** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe — TC-012517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012517.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012518** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012518.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012519** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012519.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012520** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012520.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012521** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012521.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012521.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012521.step2.void-return.json`
  - **TC-012522** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012522.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012522.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012522.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012522.step3.totals.json`
  - **TC-012523** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012523.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012523.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012523.step2.totals.json`
  - **TC-012524** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device — TC-012524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012524.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012504** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe — TC-012504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012504.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012505** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe — TC-012505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012505.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012506** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe — TC-012506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012507** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe — TC-012507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012507.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012507.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012507.step2.void-return.json`
  - **TC-012508** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe — TC-012508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012508.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012508.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012508.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012508.step3.totals.json`
  - **TC-012509** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe — TC-012509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012509.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012509.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012509.step2.totals.json`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
