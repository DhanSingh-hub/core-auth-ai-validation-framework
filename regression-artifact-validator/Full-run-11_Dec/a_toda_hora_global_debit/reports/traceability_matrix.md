# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-ef08c39659` · Filter `full-atl105` · Selection `{"network": ["A_TODA_HORA_GLOBAL"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:54:53.239180+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:54:55.009116+00:00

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
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019442 |  | PASS | test_data/TD-TC-019442.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019443 |  | PASS | test_data/TD-TC-019443.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019444 |  | PASS | test_data/TD-TC-019444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019445 |  | PASS | test_data/TD-TC-019445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019446 |  | PASS | step 1: test_data/TD-TC-019446.step1.auth-only.json; step 2: test_data/TD-TC-019446.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019447 |  | PASS | step 1: test_data/TD-TC-019447.step1.auth-only.json; step 2: test_data/TD-TC-019447.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019448 |  | PASS | step 1: test_data/TD-TC-019448.step1.auth-only.json; step 2: test_data/TD-TC-019448.step2.completion.json; step 3: test_data/TD-TC-019448.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019449 |  | PASS | step 1: test_data/TD-TC-019449.step1.auth-only.json; step 2: test_data/TD-TC-019449.step2.completion.json; step 3: test_data/TD-TC-019449.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019450 |  | PASS | step 1: test_data/TD-TC-019450.step1.auth-only.json; step 2: test_data/TD-TC-019450.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019451 |  | PASS | step 1: test_data/TD-TC-019451.step1.auth-only.json; step 2: test_data/TD-TC-019451.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019452 |  | PASS | step 1: test_data/TD-TC-019452.step1.auth-only.json; step 2: test_data/TD-TC-019452.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019453 |  | PASS | step 1: test_data/TD-TC-019453.step1.auth-only.json; step 2: test_data/TD-TC-019453.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019454 |  | PASS | step 1: test_data/TD-TC-019454.step1.auth-only.json; step 2: test_data/TD-TC-019454.step2.cancellation.json; step 3: test_data/TD-TC-019454.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019455 |  | PASS | step 1: test_data/TD-TC-019455.step1.auth-only.json; step 2: test_data/TD-TC-019455.step2.cancellation.json; step 3: test_data/TD-TC-019455.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019456 |  | PASS | step 1: test_data/TD-TC-019456.step1.auth-only.json; step 2: test_data/TD-TC-019456.step2.completion.json; step 3: test_data/TD-TC-019456.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019457 |  | PASS | step 1: test_data/TD-TC-019457.step1.auth-only.json; step 2: test_data/TD-TC-019457.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019458 |  | PASS | step 1: test_data/TD-TC-019458.step1.auth-only.json; step 2: test_data/TD-TC-019458.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019459 |  | PASS | test_data/TD-TC-019459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019460 |  | PASS | test_data/TD-TC-019460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019461 |  | PASS | test_data/TD-TC-019461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019462 |  | PASS | test_data/TD-TC-019462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019463 |  | PASS | test_data/TD-TC-019463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019464 |  | PASS | step 1: test_data/TD-TC-019464.step1.auth-only.json; step 2: test_data/TD-TC-019464.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019465 |  | PASS | step 1: test_data/TD-TC-019465.step1.auth-only.json; step 2: test_data/TD-TC-019465.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019466 |  | PASS | step 1: test_data/TD-TC-019466.step1.auth-only.json; step 2: test_data/TD-TC-019466.step2.completion.json; step 3: test_data/TD-TC-019466.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019467 |  | PASS | step 1: test_data/TD-TC-019467.step1.auth-only.json; step 2: test_data/TD-TC-019467.step2.completion.json; step 3: test_data/TD-TC-019467.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019468 |  | PASS | step 1: test_data/TD-TC-019468.step1.auth-only.json; step 2: test_data/TD-TC-019468.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019469 |  | PASS | step 1: test_data/TD-TC-019469.step1.auth-only.json; step 2: test_data/TD-TC-019469.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019470 |  | PASS | step 1: test_data/TD-TC-019470.step1.auth-only.json; step 2: test_data/TD-TC-019470.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019471 |  | PASS | step 1: test_data/TD-TC-019471.step1.auth-only.json; step 2: test_data/TD-TC-019471.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019472 |  | PASS | step 1: test_data/TD-TC-019472.step1.auth-only.json; step 2: test_data/TD-TC-019472.step2.cancellation.json; step 3: test_data/TD-TC-019472.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019473 |  | PASS | step 1: test_data/TD-TC-019473.step1.auth-only.json; step 2: test_data/TD-TC-019473.step2.cancellation.json; step 3: test_data/TD-TC-019473.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019474 |  | PASS | step 1: test_data/TD-TC-019474.step1.auth-only.json; step 2: test_data/TD-TC-019474.step2.completion.json; step 3: test_data/TD-TC-019474.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019475 |  | PASS | step 1: test_data/TD-TC-019475.step1.auth-only.json; step 2: test_data/TD-TC-019475.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019476 |  | PASS | step 1: test_data/TD-TC-019476.step1.auth-only.json; step 2: test_data/TD-TC-019476.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019477 |  | PASS | test_data/TD-TC-019477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-019514 |  | PASS | test_data/TD-TC-019514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019424 |  | PASS | test_data/TD-TC-019424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019425 |  | PASS | test_data/TD-TC-019425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019426 |  | PASS | test_data/TD-TC-019426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019427 |  | PASS | test_data/TD-TC-019427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019428 |  | PASS | step 1: test_data/TD-TC-019428.step1.auth-only.json; step 2: test_data/TD-TC-019428.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019429 |  | PASS | step 1: test_data/TD-TC-019429.step1.auth-only.json; step 2: test_data/TD-TC-019429.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019430 |  | PASS | step 1: test_data/TD-TC-019430.step1.auth-only.json; step 2: test_data/TD-TC-019430.step2.completion.json; step 3: test_data/TD-TC-019430.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019431 |  | PASS | step 1: test_data/TD-TC-019431.step1.auth-only.json; step 2: test_data/TD-TC-019431.step2.completion.json; step 3: test_data/TD-TC-019431.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019432 |  | PASS | step 1: test_data/TD-TC-019432.step1.auth-only.json; step 2: test_data/TD-TC-019432.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019433 |  | PASS | step 1: test_data/TD-TC-019433.step1.auth-only.json; step 2: test_data/TD-TC-019433.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019434 |  | PASS | step 1: test_data/TD-TC-019434.step1.auth-only.json; step 2: test_data/TD-TC-019434.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019435 |  | PASS | step 1: test_data/TD-TC-019435.step1.auth-only.json; step 2: test_data/TD-TC-019435.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019436 |  | PASS | step 1: test_data/TD-TC-019436.step1.auth-only.json; step 2: test_data/TD-TC-019436.step2.cancellation.json; step 3: test_data/TD-TC-019436.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019437 |  | PASS | step 1: test_data/TD-TC-019437.step1.auth-only.json; step 2: test_data/TD-TC-019437.step2.cancellation.json; step 3: test_data/TD-TC-019437.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019438 |  | PASS | step 1: test_data/TD-TC-019438.step1.auth-only.json; step 2: test_data/TD-TC-019438.step2.completion.json; step 3: test_data/TD-TC-019438.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019439 |  | PASS | step 1: test_data/TD-TC-019439.step1.auth-only.json; step 2: test_data/TD-TC-019439.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019440 |  | PASS | step 1: test_data/TD-TC-019440.step1.auth-only.json; step 2: test_data/TD-TC-019440.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019516 |  | PASS | test_data/TD-TC-019516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-019517 |  | PASS | test_data/TD-TC-019517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019504 |  | PASS | test_data/TD-TC-019504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019505 |  | PASS | test_data/TD-TC-019505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019506 |  | PASS | test_data/TD-TC-019506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019507 |  | PASS | step 1: test_data/TD-TC-019507.step1.balance-inquiry.json; step 2: test_data/TD-TC-019507.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019508 |  | PASS | test_data/TD-TC-019508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019509 |  | PASS | test_data/TD-TC-019509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019510 |  | PASS | test_data/TD-TC-019510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019511 |  | PASS | test_data/TD-TC-019511.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019512 |  | PASS | step 1: test_data/TD-TC-019512.step1.balance-inquiry.json; step 2: test_data/TD-TC-019512.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019513 |  | PASS | test_data/TD-TC-019513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019499 |  | PASS | test_data/TD-TC-019499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019500 |  | PASS | test_data/TD-TC-019500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019501 |  | PASS | test_data/TD-TC-019501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019502 |  | PASS | step 1: test_data/TD-TC-019502.step1.balance-inquiry.json; step 2: test_data/TD-TC-019502.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019345 |  | PASS | test_data/TD-TC-019345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019346 |  | PASS | test_data/TD-TC-019346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019347 |  | PASS | test_data/TD-TC-019347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019349 |  | PASS | test_data/TD-TC-019349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019350 |  | PASS | test_data/TD-TC-019350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019351 |  | PASS | test_data/TD-TC-019351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019352 |  | PASS | test_data/TD-TC-019352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019353 |  | PASS | test_data/TD-TC-019353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019355 |  | PASS | test_data/TD-TC-019355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019356 |  | PASS | test_data/TD-TC-019356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019363 |  | PASS | test_data/TD-TC-019363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019364 |  | PASS | test_data/TD-TC-019364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019365 |  | PASS | test_data/TD-TC-019365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019366 |  | PASS | test_data/TD-TC-019366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019367 |  | PASS | step 1: test_data/TD-TC-019367.step1.purchase.json; step 2: test_data/TD-TC-019367.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019368 |  | PASS | step 1: test_data/TD-TC-019368.step1.purchase.json; step 2: test_data/TD-TC-019368.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019369 |  | PASS | step 1: test_data/TD-TC-019369.step1.purchase.json; step 2: test_data/TD-TC-019369.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019370 |  | PASS | step 1: test_data/TD-TC-019370.step1.purchase.json; step 2: test_data/TD-TC-019370.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019371 |  | PASS | step 1: test_data/TD-TC-019371.step1.purchase.json; step 2: test_data/TD-TC-019371.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019372 |  | PASS | step 1: test_data/TD-TC-019372.step1.purchase.json; step 2: test_data/TD-TC-019372.step2.timeout-reversal.json; step 3: test_data/TD-TC-019372.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019373 |  | PASS | step 1: test_data/TD-TC-019373.step1.purchase.json; step 2: test_data/TD-TC-019373.step2.timeout-reversal.json; step 3: test_data/TD-TC-019373.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019374 |  | PASS | step 1: test_data/TD-TC-019374.step1.purchase.json; step 2: test_data/TD-TC-019374.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019375 |  | PASS | step 1: test_data/TD-TC-019375.step1.purchase.json; step 2: test_data/TD-TC-019375.step2.timeout-reversal.json; step 3: test_data/TD-TC-019375.step3.timeout-reversal.json; step 4: test_data/TD-TC-019375.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019376 |  | PASS | step 1: test_data/TD-TC-019376.step1.purchase.json; step 2: test_data/TD-TC-019376.step2.reversal.json; step 3: test_data/TD-TC-019376.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019377 |  | PASS | step 1: test_data/TD-TC-019377.step1.purchase.json; step 2: test_data/TD-TC-019377.step2.timeout-reversal.json; step 3: test_data/TD-TC-019377.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019378 |  | PASS | step 1: test_data/TD-TC-019378.step1.purchase.json; step 2: test_data/TD-TC-019378.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019380 |  | PASS | test_data/TD-TC-019380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019381 |  | PASS | test_data/TD-TC-019381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019383 |  | PASS | test_data/TD-TC-019383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019384 |  | PASS | test_data/TD-TC-019384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019385 |  | PASS | test_data/TD-TC-019385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019386 |  | PASS | test_data/TD-TC-019386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019388 |  | PASS | test_data/TD-TC-019388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019389 |  | PASS | test_data/TD-TC-019389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019390 |  | PASS | test_data/TD-TC-019390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019391 |  | PASS | test_data/TD-TC-019391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019392 |  | PASS | test_data/TD-TC-019392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019394 |  | PASS | test_data/TD-TC-019394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019395 |  | PASS | test_data/TD-TC-019395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019402 |  | PASS | test_data/TD-TC-019402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019403 |  | PASS | test_data/TD-TC-019403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019404 |  | PASS | test_data/TD-TC-019404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019405 |  | PASS | test_data/TD-TC-019405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019406 |  | PASS | test_data/TD-TC-019406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019407 |  | PASS | step 1: test_data/TD-TC-019407.step1.purchase.json; step 2: test_data/TD-TC-019407.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019408 |  | PASS | step 1: test_data/TD-TC-019408.step1.purchase.json; step 2: test_data/TD-TC-019408.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019409 |  | PASS | step 1: test_data/TD-TC-019409.step1.purchase.json; step 2: test_data/TD-TC-019409.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019410 |  | PASS | step 1: test_data/TD-TC-019410.step1.purchase.json; step 2: test_data/TD-TC-019410.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019411 |  | PASS | step 1: test_data/TD-TC-019411.step1.purchase.json; step 2: test_data/TD-TC-019411.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019412 |  | PASS | step 1: test_data/TD-TC-019412.step1.purchase.json; step 2: test_data/TD-TC-019412.step2.timeout-reversal.json; step 3: test_data/TD-TC-019412.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019413 |  | PASS | step 1: test_data/TD-TC-019413.step1.purchase.json; step 2: test_data/TD-TC-019413.step2.timeout-reversal.json; step 3: test_data/TD-TC-019413.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019414 |  | PASS | step 1: test_data/TD-TC-019414.step1.purchase.json; step 2: test_data/TD-TC-019414.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019415 |  | PASS | step 1: test_data/TD-TC-019415.step1.purchase.json; step 2: test_data/TD-TC-019415.step2.timeout-reversal.json; step 3: test_data/TD-TC-019415.step3.timeout-reversal.json; step 4: test_data/TD-TC-019415.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019416 |  | PASS | step 1: test_data/TD-TC-019416.step1.purchase.json; step 2: test_data/TD-TC-019416.step2.reversal.json; step 3: test_data/TD-TC-019416.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019417 |  | PASS | step 1: test_data/TD-TC-019417.step1.purchase.json; step 2: test_data/TD-TC-019417.step2.timeout-reversal.json; step 3: test_data/TD-TC-019417.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019418 |  | PASS | step 1: test_data/TD-TC-019418.step1.purchase.json; step 2: test_data/TD-TC-019418.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019420 |  | PASS | test_data/TD-TC-019420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019421 |  | PASS | test_data/TD-TC-019421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019423 |  | PASS | test_data/TD-TC-019423.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019300 |  | PASS | test_data/TD-TC-019300.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019301 |  | PASS | test_data/TD-TC-019301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019302 |  | PASS | test_data/TD-TC-019302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019304 |  | PASS | test_data/TD-TC-019304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019305 |  | PASS | test_data/TD-TC-019305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019306 |  | PASS | test_data/TD-TC-019306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019307 |  | PASS | test_data/TD-TC-019307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019308 |  | PASS | test_data/TD-TC-019308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019310 |  | PASS | test_data/TD-TC-019310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019311 |  | PASS | test_data/TD-TC-019311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019318 |  | PASS | test_data/TD-TC-019318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019319 |  | PASS | test_data/TD-TC-019319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019320 |  | PASS | test_data/TD-TC-019320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019321 |  | PASS | test_data/TD-TC-019321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019322 |  | PASS | test_data/TD-TC-019322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019323 |  | PASS | test_data/TD-TC-019323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019324 |  | PASS | test_data/TD-TC-019324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019325 |  | PASS | step 1: test_data/TD-TC-019325.step1.purchase.json; step 2: test_data/TD-TC-019325.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019326 |  | PASS | step 1: test_data/TD-TC-019326.step1.purchase.json; step 2: test_data/TD-TC-019326.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019327 |  | PASS | step 1: test_data/TD-TC-019327.step1.purchase.json; step 2: test_data/TD-TC-019327.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019328 |  | PASS | step 1: test_data/TD-TC-019328.step1.purchase.json; step 2: test_data/TD-TC-019328.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019329 |  | PASS | step 1: test_data/TD-TC-019329.step1.purchase.json; step 2: test_data/TD-TC-019329.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019330 |  | PASS | step 1: test_data/TD-TC-019330.step1.purchase.json; step 2: test_data/TD-TC-019330.step2.timeout-reversal.json; step 3: test_data/TD-TC-019330.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019331 |  | PASS | step 1: test_data/TD-TC-019331.step1.purchase.json; step 2: test_data/TD-TC-019331.step2.timeout-reversal.json; step 3: test_data/TD-TC-019331.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019332 |  | PASS | step 1: test_data/TD-TC-019332.step1.purchase.json; step 2: test_data/TD-TC-019332.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019333 |  | PASS | step 1: test_data/TD-TC-019333.step1.purchase.json; step 2: test_data/TD-TC-019333.step2.timeout-reversal.json; step 3: test_data/TD-TC-019333.step3.timeout-reversal.json; step 4: test_data/TD-TC-019333.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019334 |  | PASS | step 1: test_data/TD-TC-019334.step1.purchase.json; step 2: test_data/TD-TC-019334.step2.reversal.json; step 3: test_data/TD-TC-019334.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019335 |  | PASS | step 1: test_data/TD-TC-019335.step1.purchase.json; step 2: test_data/TD-TC-019335.step2.timeout-reversal.json; step 3: test_data/TD-TC-019335.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019336 |  | PASS | step 1: test_data/TD-TC-019336.step1.purchase.json; step 2: test_data/TD-TC-019336.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019339 |  | PASS | test_data/TD-TC-019339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019341 |  | PASS | test_data/TD-TC-019341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019342 |  | PASS | test_data/TD-TC-019342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019343 |  | PASS | test_data/TD-TC-019343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019344 |  | PASS | test_data/TD-TC-019344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019485 |  | PASS | test_data/TD-TC-019485.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019486 |  | PASS | test_data/TD-TC-019486.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019487 |  | PASS | test_data/TD-TC-019487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019488 |  | PASS | step 1: test_data/TD-TC-019488.step1.return.json; step 2: test_data/TD-TC-019488.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019489 |  | PASS | step 1: test_data/TD-TC-019489.step1.return.json; step 2: test_data/TD-TC-019489.step2.void-return.json; step 3: test_data/TD-TC-019489.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019490 |  | PASS | step 1: test_data/TD-TC-019490.step1.return.json; step 2: test_data/TD-TC-019490.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019491 |  | PASS | test_data/TD-TC-019491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019492 |  | PASS | test_data/TD-TC-019492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019493 |  | PASS | test_data/TD-TC-019493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019494 |  | PASS | test_data/TD-TC-019494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019495 |  | PASS | step 1: test_data/TD-TC-019495.step1.return.json; step 2: test_data/TD-TC-019495.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019496 |  | PASS | step 1: test_data/TD-TC-019496.step1.return.json; step 2: test_data/TD-TC-019496.step2.void-return.json; step 3: test_data/TD-TC-019496.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019497 |  | PASS | step 1: test_data/TD-TC-019497.step1.return.json; step 2: test_data/TD-TC-019497.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019498 |  | PASS | test_data/TD-TC-019498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019478 |  | PASS | test_data/TD-TC-019478.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019479 |  | PASS | test_data/TD-TC-019479.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019480 |  | PASS | test_data/TD-TC-019480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019481 |  | PASS | step 1: test_data/TD-TC-019481.step1.return.json; step 2: test_data/TD-TC-019481.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019482 |  | PASS | step 1: test_data/TD-TC-019482.step1.return.json; step 2: test_data/TD-TC-019482.step2.void-return.json; step 3: test_data/TD-TC-019482.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019483 |  | PASS | step 1: test_data/TD-TC-019483.step1.return.json; step 2: test_data/TD-TC-019483.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F057550C | BUYPASS ATL105 A Toda Hora Global Debit | TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F057550C — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 A Toda Hora Global Debit
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019442** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019442.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019443** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019443.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019444** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019444.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019445** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019445.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019446** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019446.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019446.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019446.step2.cancellation.json`
  - **TC-019447** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019447.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019447.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019447.step2.completion.json`
  - **TC-019448** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019448.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019448.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019448.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-019448.step3.reversal.json`
  - **TC-019449** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019449.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019449.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019449.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019449.step3.timeout-reversal.json`
  - **TC-019450** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019450.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019450.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019450.step2.completion.json`
  - **TC-019451** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019451.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019451.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019451.step2.completion.json`
  - **TC-019452** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019452.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019452.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019452.step2.cancellation.json`
  - **TC-019453** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019453.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019453.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-019453.step2.split-tender.json`
  - **TC-019454** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019454.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019454.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019454.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-019454.step3.cancellation.json`
  - **TC-019455** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019455.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019455.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019455.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019455.step3.totals.json`
  - **TC-019456** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019456.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019456.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019456.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019456.step3.totals.json`
  - **TC-019457** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019457.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019457.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019457.step2.totals.json`
  - **TC-019458** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019458.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019458.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019458.step2.completion.json`
  - **TC-019459** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe — TC-019459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019459.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019460** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019460.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019461** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019461.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019462** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019462.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019463** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019463.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019464** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019464.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019464.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019464.step2.cancellation.json`
  - **TC-019465** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019465.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019465.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019465.step2.completion.json`
  - **TC-019466** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019466.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019466.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019466.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-019466.step3.reversal.json`
  - **TC-019467** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019467.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019467.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019467.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019467.step3.timeout-reversal.json`
  - **TC-019468** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019468.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019468.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019468.step2.completion.json`
  - **TC-019469** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019469.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019469.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019469.step2.completion.json`
  - **TC-019470** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019470.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019470.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019470.step2.cancellation.json`
  - **TC-019471** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019471.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019471.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-019471.step2.split-tender.json`
  - **TC-019472** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019472.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019472.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019472.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-019472.step3.cancellation.json`
  - **TC-019473** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019473.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019473.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019473.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019473.step3.totals.json`
  - **TC-019474** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019474.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019474.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019474.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019474.step3.totals.json`
  - **TC-019475** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019475.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019475.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019475.step2.totals.json`
  - **TC-019476** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019476.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019476.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019476.step2.completion.json`
  - **TC-019477** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019477.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019514** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device — TC-019514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019514.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019424** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019424.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019425** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019425.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019426** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019426.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019427** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019427.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019428** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019428.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019428.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019428.step2.cancellation.json`
  - **TC-019429** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019429.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019429.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019429.step2.completion.json`
  - **TC-019430** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019430.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019430.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019430.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-019430.step3.reversal.json`
  - **TC-019431** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019431.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019431.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019431.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019431.step3.timeout-reversal.json`
  - **TC-019432** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019432.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019432.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019432.step2.completion.json`
  - **TC-019433** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019433.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019433.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019433.step2.completion.json`
  - **TC-019434** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019434.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019434.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019434.step2.cancellation.json`
  - **TC-019435** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019435.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019435.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-019435.step2.split-tender.json`
  - **TC-019436** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019436.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019436.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019436.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-019436.step3.cancellation.json`
  - **TC-019437** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019437.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019437.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-019437.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019437.step3.totals.json`
  - **TC-019438** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019438.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019438.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019438.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019438.step3.totals.json`
  - **TC-019439** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019439.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019439.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019439.step2.totals.json`
  - **TC-019440** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019440.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-019440.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-019440.step2.completion.json`
  - **TC-019516** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019516.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-019517** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe — TC-019517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019517.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019504** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe — TC-019504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019504.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019505** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe — TC-019505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019505.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019506** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe — TC-019506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019506.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019507** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe — TC-019507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019507.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019507.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019507.step2.totals.json`
  - **TC-019508** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe — TC-019508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019508.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019509** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-019509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019509.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019510** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-019510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019510.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019511** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-019511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019511.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019512** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-019512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019512.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019512.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019512.step2.totals.json`
  - **TC-019513** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-019513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019499** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe — TC-019499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019499.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019500** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe — TC-019500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019500.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019501** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe — TC-019501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019501.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019502** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe — TC-019502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019502.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019502.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019502.step2.totals.json`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019345** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019345.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019346** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019346.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019347** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019347.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019349** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019349.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019350** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019350.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019351** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019351.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019352** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019352.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019353** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019353.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019355** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019355.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019356** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019356.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019363** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019363.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019364** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019364.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019365** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019365.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019366** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019366.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019367** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019367.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019367.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019367.step2.reversal.json`
  - **TC-019368** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019368.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019368.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019368.step2.timeout-reversal.json`
  - **TC-019369** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019369.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019369.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019369.step2.void.json`
  - **TC-019370** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019370.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019370.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019370.step2.timeout-reversal.json`
  - **TC-019371** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019371.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019371.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019371.step2.split-tender.json`
  - **TC-019372** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019372.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019372.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019372.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019372.step3.timeout-reversal.json`
  - **TC-019373** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019373.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019373.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019373.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019373.step3.purchase.json`
  - **TC-019374** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019374.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019374.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019374.step2.timeout-reversal.json`
  - **TC-019375** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019375.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019375.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019375.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019375.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019375.step4.timeout-reversal.json`
  - **TC-019376** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019376.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019376.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019376.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019376.step3.totals.json`
  - **TC-019377** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019377.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019377.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019377.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019377.step3.totals.json`
  - **TC-019378** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019378.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019378.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019378.step2.totals.json`
  - **TC-019380** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019380.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019381** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019381.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019383** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019383.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019384** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019384.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019385** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019385.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019386** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019386.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019388** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019388.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019389** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019389.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019390** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019390.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019391** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019391.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019392** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019392.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019394** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019394.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019395** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019395.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019402** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019402.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019403** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019403.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019404** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019404.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019405** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019405.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019406** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019406.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019407** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019407.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019407.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019407.step2.reversal.json`
  - **TC-019408** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019408.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019408.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019408.step2.timeout-reversal.json`
  - **TC-019409** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019409.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019409.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019409.step2.void.json`
  - **TC-019410** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019410.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019410.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019410.step2.timeout-reversal.json`
  - **TC-019411** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019411.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019411.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019411.step2.split-tender.json`
  - **TC-019412** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019412.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019412.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019412.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019412.step3.timeout-reversal.json`
  - **TC-019413** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019413.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019413.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019413.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019413.step3.purchase.json`
  - **TC-019414** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019414.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019414.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019414.step2.timeout-reversal.json`
  - **TC-019415** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019415.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019415.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019415.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019415.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019415.step4.timeout-reversal.json`
  - **TC-019416** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019416.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019416.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019416.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019416.step3.totals.json`
  - **TC-019417** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019417.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019417.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019417.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019417.step3.totals.json`
  - **TC-019418** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019418.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019418.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019418.step2.totals.json`
  - **TC-019420** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019420.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019421** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019421.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019423** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-019423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019423.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019300** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019300.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019301** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019301.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019302** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019302.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019304** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019304.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019305** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019305.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019306** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019306.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019307** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019307.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019308** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019308.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019310** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019310.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019311** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019311.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019318** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019318.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019319** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019319.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019320** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019320.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019321** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019321.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019322** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019322.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019323** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019323.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019324** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019324.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019325** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019325.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019325.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019325.step2.reversal.json`
  - **TC-019326** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019326.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019326.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019326.step2.timeout-reversal.json`
  - **TC-019327** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019327.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019327.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019327.step2.void.json`
  - **TC-019328** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019328.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019328.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019328.step2.timeout-reversal.json`
  - **TC-019329** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019329.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019329.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019329.step2.split-tender.json`
  - **TC-019330** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019330.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019330.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019330.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019330.step3.timeout-reversal.json`
  - **TC-019331** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019331.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019331.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019331.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019331.step3.purchase.json`
  - **TC-019332** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019332.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019332.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019332.step2.timeout-reversal.json`
  - **TC-019333** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019333.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019333.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019333.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019333.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019333.step4.timeout-reversal.json`
  - **TC-019334** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019334.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019334.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019334.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019334.step3.totals.json`
  - **TC-019335** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019335.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019335.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019335.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019335.step3.totals.json`
  - **TC-019336** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019336.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019336.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019336.step2.totals.json`
  - **TC-019339** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019339.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019341** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019341.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019342** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019342.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019343** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019343.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019344** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe — TC-019344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019344.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019485** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019485.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019486** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019486.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019487** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019487.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019488** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019488.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019488.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019488.step2.void-return.json`
  - **TC-019489** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019489.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019489.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019489.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019489.step3.totals.json`
  - **TC-019490** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019490.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019490.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019490.step2.totals.json`
  - **TC-019491** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe — TC-019491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019491.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019492** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019492.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019493** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019493.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019494** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019494.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019495** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019495.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019495.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019495.step2.void-return.json`
  - **TC-019496** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019496.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019496.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019496.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019496.step3.totals.json`
  - **TC-019497** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019497.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019497.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019497.step2.totals.json`
  - **TC-019498** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device — TC-019498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019498.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019478** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe — TC-019478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019478.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019479** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe — TC-019479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019479.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019480** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe — TC-019480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019480.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019481** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe — TC-019481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019481.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019481.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019481.step2.void-return.json`
  - **TC-019482** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe — TC-019482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019482.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019482.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019482.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019482.step3.totals.json`
  - **TC-019483** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe — TC-019483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019483.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019483.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019483.step2.totals.json`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
