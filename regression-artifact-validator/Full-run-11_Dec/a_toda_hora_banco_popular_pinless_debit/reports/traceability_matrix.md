# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-b2fc8c5432` · Filter `full-atl105` · Selection `{"network": ["A_TODA_HORA_BANCO_POPULAR"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:10:01.791117+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:10:03.570947+00:00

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
| BR-735E5194 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012582 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012583 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012584 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012585 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012586 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012587 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012588 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012589 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012590 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012591 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012592 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012593 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012594 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012595 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012596 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012597 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012598 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012599 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012600 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012601 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012602 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012603 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012604 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012605 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012606 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012607 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012608 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012609 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012620 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012544 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012545 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012546 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012547 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012548 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012549 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012550 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012551 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012552 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012553 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012554 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012555 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012556 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012557 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012558 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012559 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012560 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012561 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012562 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012563 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012564 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012565 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012566 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012567 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012568 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012569 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012570 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012572 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012573 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012574 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012575 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012576 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012577 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012578 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012579 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012580 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012581 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012618 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012619 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012614 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012615 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012616 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012610 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012611 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012613 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012617 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-735E5194 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012582** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012582 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012583** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012583 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012584** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012584 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012585** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012585 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012586** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012586 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012587** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012587 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012588** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012588 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012589** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012589 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012590** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012590 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012591** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012592** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012592 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012593** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012593 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012594** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012594 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012595** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012595 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012596** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012596 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012597** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012597 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012598** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012598 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-012599** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012599 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-012600** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012600 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012601** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012601 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012602** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012602 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-012603** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012603 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-012604** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012604 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012605** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012605 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012606** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012606 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012607** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012607 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012608** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012608 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012609** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012609 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012620** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-012620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012620 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012544** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012544 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012545** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012545 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012546** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012546 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012547** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012547 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012548** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012548 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012549** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012549 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012550** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012550 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012551** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012551 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012552** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012552 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012553** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012553 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012554** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012554 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012555** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012555 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012556** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012556 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012557** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012557 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012558** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012558 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012559** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012559 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012560** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012560 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012561** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012561 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012562** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012562 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012563** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012563 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-012564** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012564 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-012565** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012565 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012566** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012566 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-012567** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012567 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-012568** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012568 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-012569** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012569 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012570** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012570 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012572** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012572 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012573** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012573 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012574** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012574 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012575** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012575 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012576** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012576 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012577** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012577 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012578** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012578 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012579** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012579 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012580** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012580 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012581** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012581 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012618** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012618 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012619** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-012619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012619 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012614** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-012614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012614 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012615** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-012615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012615 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-012616** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-012616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012616 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012610** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-012610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012610 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-012611** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-012611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012611 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-012613** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-012613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012613 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-012617** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-012617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-012617 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-012544`
- `TC-012545`
- `TC-012546`
- `TC-012547`
- `TC-012548`
- `TC-012549`
- `TC-012550`
- `TC-012551`
- `TC-012552`
- `TC-012553`
- `TC-012554`
- `TC-012555`
- `TC-012556`
- `TC-012557`
- `TC-012558`
- `TC-012559`
- `TC-012560`
- `TC-012561`
- `TC-012562`
- `TC-012563`
- `TC-012564`
- `TC-012565`
- `TC-012566`
- `TC-012567`
- `TC-012568`
- `TC-012569`
- `TC-012570`
- `TC-012572`
- `TC-012573`
- `TC-012574`
- `TC-012575`
- `TC-012576`
- `TC-012577`
- `TC-012578`
- `TC-012579`
- `TC-012580`
- `TC-012581`
- `TC-012582`
- `TC-012583`
- `TC-012584`
- `TC-012585`
- `TC-012586`
- `TC-012587`
- `TC-012588`
- `TC-012589`
- `TC-012590`
- `TC-012591`
- `TC-012592`
- `TC-012593`
- `TC-012594`
- `TC-012595`
- `TC-012596`
- `TC-012597`
- `TC-012598`
- `TC-012599`
- `TC-012600`
- `TC-012601`
- `TC-012602`
- `TC-012603`
- `TC-012604`
- `TC-012605`
- `TC-012606`
- `TC-012607`
- `TC-012608`
- `TC-012609`
- `TC-012610`
- `TC-012611`
- `TC-012613`
- `TC-012614`
- `TC-012615`
- `TC-012616`
- `TC-012617`
- `TC-012618`
- `TC-012619`
- `TC-012620`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
