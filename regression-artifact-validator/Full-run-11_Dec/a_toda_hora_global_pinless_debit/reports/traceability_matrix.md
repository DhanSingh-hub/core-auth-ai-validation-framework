# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-baea4b6d89` · Filter `full-atl105` · Selection `{"network": ["A_TODA_HORA_GLOBAL"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:56:35.214247+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:56:36.343095+00:00

## 1. Summary

| Metric | Value |
| --- | --- |
| Total business requirements | 1 |
| Requirements with ≥ 1 scenario | 1 |
| Requirements with ≥ 1 test case | 1 |
| Requirements fully traced to test data | 0 |
| Requirements not applicable (output-only element) | 0 |
| Requirement coverage | 100.0% |
| Full-chain coverage | 0.0% |
| Total scenarios / test cases | 30 / 75 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-B40C74CD | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019556 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019557 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019558 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019559 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019560 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019561 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019562 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019563 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019564 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019565 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019566 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019567 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019568 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019569 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019570 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019571 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019572 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019573 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019574 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019575 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019576 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019577 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019578 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019579 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019580 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019581 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019582 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019583 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019594 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019518 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019519 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019520 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019521 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019522 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019523 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019524 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019525 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019526 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019527 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019528 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019529 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019530 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019531 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019532 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019533 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019534 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019535 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019536 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019537 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019538 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019539 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019540 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019541 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019542 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019543 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019544 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019546 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019547 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019548 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019549 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019550 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019551 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019552 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019553 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019554 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019555 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019592 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019593 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019588 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019589 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019590 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019584 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019585 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019587 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019591 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-B40C74CD — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 A Toda Hora Global PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019556** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019556 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019557** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019557 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019558** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019558 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019559** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019559 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019560** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019560 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019561** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019561 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019562** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019562 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019563** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019563 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019564** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019564 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019565** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019565 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019566** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019566 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019567** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019567 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019568** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019568 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019569** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019569 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019570** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019570 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019571** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019571 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019572** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019572 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-019573** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019573 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-019574** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019574 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019575** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019575 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019576** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019576 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-019577** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019577 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-019578** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019578 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019579** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019579 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019580** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019580 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019581** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019581 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019582** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019582 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019583** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019583 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019594** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-019594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019594 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019518** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019518 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019519** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019519 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019520** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019520 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019521** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019521 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019522** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019522 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019523** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019523 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019524** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019524 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019525** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019525 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019526** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019526 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019527** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019527 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019528** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019528 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019529** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019529 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019530** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019530 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019531** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019531 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019532** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019532 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019533** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019533 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019534** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019534 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019535** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019535 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019536** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019536 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019537** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019537 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-019538** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019538 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-019539** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019539 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019540** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019540 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-019541** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019541 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-019542** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019542 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-019543** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019543 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019544** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019544 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019546** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019546 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019547** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019547 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019548** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019548 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019549** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019549 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019550** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019550 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019551** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019551 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019552** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019552 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019553** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019553 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019554** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019554 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019555** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019555 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019592** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019592 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019593** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-019593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019593 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019588** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-019588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019588 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019589** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-019589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019589 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-019590** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-019590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019590 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019584** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-019584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019584 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-019585** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-019585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019585 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-019587** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-019587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019587 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-019591** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-019591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-019591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-019518`
- `TC-019519`
- `TC-019520`
- `TC-019521`
- `TC-019522`
- `TC-019523`
- `TC-019524`
- `TC-019525`
- `TC-019526`
- `TC-019527`
- `TC-019528`
- `TC-019529`
- `TC-019530`
- `TC-019531`
- `TC-019532`
- `TC-019533`
- `TC-019534`
- `TC-019535`
- `TC-019536`
- `TC-019537`
- `TC-019538`
- `TC-019539`
- `TC-019540`
- `TC-019541`
- `TC-019542`
- `TC-019543`
- `TC-019544`
- `TC-019546`
- `TC-019547`
- `TC-019548`
- `TC-019549`
- `TC-019550`
- `TC-019551`
- `TC-019552`
- `TC-019553`
- `TC-019554`
- `TC-019555`
- `TC-019556`
- `TC-019557`
- `TC-019558`
- `TC-019559`
- `TC-019560`
- `TC-019561`
- `TC-019562`
- `TC-019563`
- `TC-019564`
- `TC-019565`
- `TC-019566`
- `TC-019567`
- `TC-019568`
- `TC-019569`
- `TC-019570`
- `TC-019571`
- `TC-019572`
- `TC-019573`
- `TC-019574`
- `TC-019575`
- `TC-019576`
- `TC-019577`
- `TC-019578`
- `TC-019579`
- `TC-019580`
- `TC-019581`
- `TC-019582`
- `TC-019583`
- `TC-019584`
- `TC-019585`
- `TC-019587`
- `TC-019588`
- `TC-019589`
- `TC-019590`
- `TC-019591`
- `TC-019592`
- `TC-019593`
- `TC-019594`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
