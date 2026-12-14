# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-88470c566c` · Filter `full-atl105` · Selection `{"network": ["A_TODA_HORA_BANCO_POPULAR"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:11:24.701887+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:11:26.144243+00:00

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
| Total scenarios / test cases | 84 / 148 |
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
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012791 |  | PASS | test_data/TD-TC-012791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012792 |  | PASS | test_data/TD-TC-012792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012793 |  | PASS | step 1: test_data/TD-TC-012793.step1.balance-inquiry.json; step 2: test_data/TD-TC-012793.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012794 |  | PASS | test_data/TD-TC-012794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012799 |  | PASS | test_data/TD-TC-012799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012800 |  | PASS | test_data/TD-TC-012800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012801 |  | PASS | step 1: test_data/TD-TC-012801.step1.balance-inquiry.json; step 2: test_data/TD-TC-012801.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-012802 |  | PASS | test_data/TD-TC-012802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012787 |  | PASS | test_data/TD-TC-012787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012788 |  | PASS | test_data/TD-TC-012788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-012789 |  | PASS | step 1: test_data/TD-TC-012789.step1.balance-inquiry.json; step 2: test_data/TD-TC-012789.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-012795 |  | PASS | test_data/TD-TC-012795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-012796 |  | PASS | test_data/TD-TC-012796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-012797 |  | PASS | step 1: test_data/TD-TC-012797.step1.balance-inquiry.json; step 2: test_data/TD-TC-012797.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-012798 |  | PASS | test_data/TD-TC-012798.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012662 |  | PASS | test_data/TD-TC-012662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012663 |  | PASS | test_data/TD-TC-012663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012665 |  | PASS | test_data/TD-TC-012665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012666 |  | PASS | test_data/TD-TC-012666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012667 |  | PASS | test_data/TD-TC-012667.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012669 |  | PASS | test_data/TD-TC-012669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012670 |  | PASS | test_data/TD-TC-012670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012674 |  | PASS | test_data/TD-TC-012674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012675 |  | PASS | test_data/TD-TC-012675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012676 |  | PASS | test_data/TD-TC-012676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012677 |  | PASS | test_data/TD-TC-012677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012679 |  | PASS | step 1: test_data/TD-TC-012679.step1.purchase.json; step 2: test_data/TD-TC-012679.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012680 |  | PASS | step 1: test_data/TD-TC-012680.step1.purchase.json; step 2: test_data/TD-TC-012680.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012681 |  | PASS | step 1: test_data/TD-TC-012681.step1.purchase.json; step 2: test_data/TD-TC-012681.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012682 |  | PASS | step 1: test_data/TD-TC-012682.step1.purchase.json; step 2: test_data/TD-TC-012682.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012683 |  | PASS | step 1: test_data/TD-TC-012683.step1.purchase.json; step 2: test_data/TD-TC-012683.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012684 |  | PASS | step 1: test_data/TD-TC-012684.step1.purchase.json; step 2: test_data/TD-TC-012684.step2.timeout-reversal.json; step 3: test_data/TD-TC-012684.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012685 |  | PASS | step 1: test_data/TD-TC-012685.step1.purchase.json; step 2: test_data/TD-TC-012685.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012686 |  | PASS | step 1: test_data/TD-TC-012686.step1.purchase.json; step 2: test_data/TD-TC-012686.step2.timeout-reversal.json; step 3: test_data/TD-TC-012686.step3.timeout-reversal.json; step 4: test_data/TD-TC-012686.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012687 |  | PASS | step 1: test_data/TD-TC-012687.step1.purchase.json; step 2: test_data/TD-TC-012687.step2.reversal.json; step 3: test_data/TD-TC-012687.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012688 |  | PASS | step 1: test_data/TD-TC-012688.step1.purchase.json; step 2: test_data/TD-TC-012688.step2.timeout-reversal.json; step 3: test_data/TD-TC-012688.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012689 |  | PASS | step 1: test_data/TD-TC-012689.step1.purchase.json; step 2: test_data/TD-TC-012689.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012691 |  | PASS | test_data/TD-TC-012691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012692 |  | PASS | test_data/TD-TC-012692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012694 |  | PASS | test_data/TD-TC-012694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012729 |  | PASS | test_data/TD-TC-012729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012730 |  | PASS | test_data/TD-TC-012730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012732 |  | PASS | test_data/TD-TC-012732.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012733 |  | PASS | test_data/TD-TC-012733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012734 |  | PASS | test_data/TD-TC-012734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012736 |  | PASS | test_data/TD-TC-012736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012737 |  | PASS | test_data/TD-TC-012737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012741 |  | PASS | test_data/TD-TC-012741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012742 |  | PASS | test_data/TD-TC-012742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012743 |  | PASS | test_data/TD-TC-012743.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012744 |  | PASS | test_data/TD-TC-012744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012746 |  | PASS | test_data/TD-TC-012746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012747 |  | PASS | step 1: test_data/TD-TC-012747.step1.purchase.json; step 2: test_data/TD-TC-012747.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012748 |  | PASS | step 1: test_data/TD-TC-012748.step1.purchase.json; step 2: test_data/TD-TC-012748.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012749 |  | PASS | step 1: test_data/TD-TC-012749.step1.purchase.json; step 2: test_data/TD-TC-012749.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012750 |  | PASS | step 1: test_data/TD-TC-012750.step1.purchase.json; step 2: test_data/TD-TC-012750.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012751 |  | PASS | step 1: test_data/TD-TC-012751.step1.purchase.json; step 2: test_data/TD-TC-012751.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012752 |  | PASS | step 1: test_data/TD-TC-012752.step1.purchase.json; step 2: test_data/TD-TC-012752.step2.timeout-reversal.json; step 3: test_data/TD-TC-012752.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012753 |  | PASS | step 1: test_data/TD-TC-012753.step1.purchase.json; step 2: test_data/TD-TC-012753.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012754 |  | PASS | step 1: test_data/TD-TC-012754.step1.purchase.json; step 2: test_data/TD-TC-012754.step2.timeout-reversal.json; step 3: test_data/TD-TC-012754.step3.timeout-reversal.json; step 4: test_data/TD-TC-012754.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012755 |  | PASS | step 1: test_data/TD-TC-012755.step1.purchase.json; step 2: test_data/TD-TC-012755.step2.reversal.json; step 3: test_data/TD-TC-012755.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012756 |  | PASS | step 1: test_data/TD-TC-012756.step1.purchase.json; step 2: test_data/TD-TC-012756.step2.timeout-reversal.json; step 3: test_data/TD-TC-012756.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012757 |  | PASS | step 1: test_data/TD-TC-012757.step1.purchase.json; step 2: test_data/TD-TC-012757.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012759 |  | PASS | test_data/TD-TC-012759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012760 |  | PASS | test_data/TD-TC-012760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012762 |  | PASS | test_data/TD-TC-012762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012621 |  | PASS | test_data/TD-TC-012621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012622 |  | PASS | test_data/TD-TC-012622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012624 |  | PASS | test_data/TD-TC-012624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012625 |  | PASS | test_data/TD-TC-012625.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012626 |  | PASS | test_data/TD-TC-012626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012628 |  | PASS | test_data/TD-TC-012628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012629 |  | PASS | test_data/TD-TC-012629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012633 |  | PASS | test_data/TD-TC-012633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012634 |  | PASS | test_data/TD-TC-012634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012635 |  | PASS | test_data/TD-TC-012635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012636 |  | PASS | test_data/TD-TC-012636.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012637 |  | PASS | test_data/TD-TC-012637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012639 |  | PASS | test_data/TD-TC-012639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012640 |  | PASS | test_data/TD-TC-012640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012641 |  | PASS | step 1: test_data/TD-TC-012641.step1.purchase.json; step 2: test_data/TD-TC-012641.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012642 |  | PASS | step 1: test_data/TD-TC-012642.step1.purchase.json; step 2: test_data/TD-TC-012642.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012643 |  | PASS | step 1: test_data/TD-TC-012643.step1.purchase.json; step 2: test_data/TD-TC-012643.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012644 |  | PASS | step 1: test_data/TD-TC-012644.step1.purchase.json; step 2: test_data/TD-TC-012644.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012645 |  | PASS | step 1: test_data/TD-TC-012645.step1.purchase.json; step 2: test_data/TD-TC-012645.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012646 |  | PASS | step 1: test_data/TD-TC-012646.step1.purchase.json; step 2: test_data/TD-TC-012646.step2.timeout-reversal.json; step 3: test_data/TD-TC-012646.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012647 |  | PASS | step 1: test_data/TD-TC-012647.step1.purchase.json; step 2: test_data/TD-TC-012647.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012648 |  | PASS | step 1: test_data/TD-TC-012648.step1.purchase.json; step 2: test_data/TD-TC-012648.step2.timeout-reversal.json; step 3: test_data/TD-TC-012648.step3.timeout-reversal.json; step 4: test_data/TD-TC-012648.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012649 |  | PASS | step 1: test_data/TD-TC-012649.step1.purchase.json; step 2: test_data/TD-TC-012649.step2.reversal.json; step 3: test_data/TD-TC-012649.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012650 |  | PASS | step 1: test_data/TD-TC-012650.step1.purchase.json; step 2: test_data/TD-TC-012650.step2.timeout-reversal.json; step 3: test_data/TD-TC-012650.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012651 |  | PASS | step 1: test_data/TD-TC-012651.step1.purchase.json; step 2: test_data/TD-TC-012651.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012654 |  | PASS | test_data/TD-TC-012654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012656 |  | PASS | test_data/TD-TC-012656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012657 |  | PASS | test_data/TD-TC-012657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012658 |  | PASS | test_data/TD-TC-012658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012659 |  | PASS | test_data/TD-TC-012659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012660 |  | PASS | test_data/TD-TC-012660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012661 |  | PASS | test_data/TD-TC-012661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012695 |  | PASS | test_data/TD-TC-012695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012696 |  | PASS | test_data/TD-TC-012696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012698 |  | PASS | test_data/TD-TC-012698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012699 |  | PASS | test_data/TD-TC-012699.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012700 |  | PASS | test_data/TD-TC-012700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012702 |  | PASS | test_data/TD-TC-012702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012703 |  | PASS | test_data/TD-TC-012703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012707 |  | PASS | test_data/TD-TC-012707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012708 |  | PASS | test_data/TD-TC-012708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012709 |  | PASS | test_data/TD-TC-012709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012710 |  | PASS | test_data/TD-TC-012710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012712 |  | PASS | test_data/TD-TC-012712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012713 |  | PASS | step 1: test_data/TD-TC-012713.step1.purchase.json; step 2: test_data/TD-TC-012713.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012714 |  | PASS | step 1: test_data/TD-TC-012714.step1.purchase.json; step 2: test_data/TD-TC-012714.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012715 |  | PASS | step 1: test_data/TD-TC-012715.step1.purchase.json; step 2: test_data/TD-TC-012715.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012716 |  | PASS | step 1: test_data/TD-TC-012716.step1.purchase.json; step 2: test_data/TD-TC-012716.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012717 |  | PASS | step 1: test_data/TD-TC-012717.step1.purchase.json; step 2: test_data/TD-TC-012717.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012718 |  | PASS | step 1: test_data/TD-TC-012718.step1.purchase.json; step 2: test_data/TD-TC-012718.step2.timeout-reversal.json; step 3: test_data/TD-TC-012718.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012719 |  | PASS | step 1: test_data/TD-TC-012719.step1.purchase.json; step 2: test_data/TD-TC-012719.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012720 |  | PASS | step 1: test_data/TD-TC-012720.step1.purchase.json; step 2: test_data/TD-TC-012720.step2.timeout-reversal.json; step 3: test_data/TD-TC-012720.step3.timeout-reversal.json; step 4: test_data/TD-TC-012720.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012721 |  | PASS | step 1: test_data/TD-TC-012721.step1.purchase.json; step 2: test_data/TD-TC-012721.step2.reversal.json; step 3: test_data/TD-TC-012721.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012722 |  | PASS | step 1: test_data/TD-TC-012722.step1.purchase.json; step 2: test_data/TD-TC-012722.step2.timeout-reversal.json; step 3: test_data/TD-TC-012722.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012723 |  | PASS | step 1: test_data/TD-TC-012723.step1.purchase.json; step 2: test_data/TD-TC-012723.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012725 |  | PASS | test_data/TD-TC-012725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012726 |  | PASS | test_data/TD-TC-012726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL | business_scenario | request | TC-012728 |  | PASS | test_data/TD-TC-012728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012769 |  | PASS | test_data/TD-TC-012769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012770 |  | PASS | test_data/TD-TC-012770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012771 |  | PASS | step 1: test_data/TD-TC-012771.step1.return.json; step 2: test_data/TD-TC-012771.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012772 |  | PASS | step 1: test_data/TD-TC-012772.step1.return.json; step 2: test_data/TD-TC-012772.step2.void-return.json; step 3: test_data/TD-TC-012772.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012773 |  | PASS | step 1: test_data/TD-TC-012773.step1.return.json; step 2: test_data/TD-TC-012773.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012774 |  | PASS | test_data/TD-TC-012774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012781 |  | PASS | test_data/TD-TC-012781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012782 |  | PASS | test_data/TD-TC-012782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012783 |  | PASS | step 1: test_data/TD-TC-012783.step1.return.json; step 2: test_data/TD-TC-012783.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012784 |  | PASS | step 1: test_data/TD-TC-012784.step1.return.json; step 2: test_data/TD-TC-012784.step2.void-return.json; step 3: test_data/TD-TC-012784.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012785 |  | PASS | step 1: test_data/TD-TC-012785.step1.return.json; step 2: test_data/TD-TC-012785.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012786 |  | PASS | test_data/TD-TC-012786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-012803 |  | PASS | test_data/TD-TC-012803.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012763 |  | PASS | test_data/TD-TC-012763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012764 |  | PASS | test_data/TD-TC-012764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012765 |  | PASS | step 1: test_data/TD-TC-012765.step1.return.json; step 2: test_data/TD-TC-012765.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012766 |  | PASS | step 1: test_data/TD-TC-012766.step1.return.json; step 2: test_data/TD-TC-012766.step2.void-return.json; step 3: test_data/TD-TC-012766.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-012767 |  | PASS | step 1: test_data/TD-TC-012767.step1.return.json; step 2: test_data/TD-TC-012767.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL | business_scenario | request | TC-012775 |  | PASS | test_data/TD-TC-012775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL | business_scenario | request | TC-012776 |  | PASS | test_data/TD-TC-012776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL | business_scenario | request | TC-012777 |  | PASS | step 1: test_data/TD-TC-012777.step1.return.json; step 2: test_data/TD-TC-012777.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL | business_scenario | request | TC-012778 |  | PASS | step 1: test_data/TD-TC-012778.step1.return.json; step 2: test_data/TD-TC-012778.step2.void-return.json; step 3: test_data/TD-TC-012778.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL | business_scenario | request | TC-012779 |  | PASS | step 1: test_data/TD-TC-012779.step1.return.json; step 2: test_data/TD-TC-012779.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL | business_scenario | request | TC-012780 |  | PASS | test_data/TD-TC-012780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-452B1060 | BUYPASS ATL105 A Toda Hora Banco Popular EBT | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-452B1060 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 A Toda Hora Banco Popular EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012791** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe — TC-012791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012791.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012792** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe — TC-012792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012792.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012793** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe — TC-012793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012793.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012793.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012793.step2.totals.json`
  - **TC-012794** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe — TC-012794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012794.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012799** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-012799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012799.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012800** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-012800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012800.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012801** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-012801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012801.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012801.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012801.step2.totals.json`
  - **TC-012802** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-012802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012802.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012787** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe — TC-012787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012787.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012788** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe — TC-012788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012788.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012789** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe — TC-012789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012789.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012789.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012789.step2.totals.json`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012795** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed — TC-012795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012795.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012796** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed — TC-012796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012796.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-012797** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed — TC-012797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012797.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-012797.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012797.step2.totals.json`
  - **TC-012798** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed — TC-012798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012798.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012662** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012662.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012663** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012663.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012665** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012665.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012666** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012666.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012667** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012667.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012669** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012669.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012670** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012670.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012674** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012674.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012675** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012675.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012676** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012676.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012677** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012677.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012679** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012679.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012679.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012679.step2.reversal.json`
  - **TC-012680** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012680.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012680.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012680.step2.timeout-reversal.json`
  - **TC-012681** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012681.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012681.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012681.step2.void.json`
  - **TC-012682** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012682.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012682.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012682.step2.timeout-reversal.json`
  - **TC-012683** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012683.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012683.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012683.step2.split-tender.json`
  - **TC-012684** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012684.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012684.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012684.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012684.step3.purchase.json`
  - **TC-012685** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012685.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012685.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012685.step2.timeout-reversal.json`
  - **TC-012686** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012686.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012686.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012686.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012686.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012686.step4.timeout-reversal.json`
  - **TC-012687** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012687.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012687.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012687.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012687.step3.totals.json`
  - **TC-012688** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012688.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012688.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012688.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012688.step3.totals.json`
  - **TC-012689** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012689.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012689.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012689.step2.totals.json`
  - **TC-012691** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012691.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012692** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012692.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012694** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe — TC-012694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012694.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012729** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012729.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012730** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012730.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012732** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012732.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012733** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012733.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012734** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012734.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012736** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012736.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012737** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012737.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012741** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012741.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012742** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012742.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012743** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012743.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012744** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012744.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012746** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012746.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012747** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012747.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012747.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012747.step2.reversal.json`
  - **TC-012748** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012748.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012748.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012748.step2.timeout-reversal.json`
  - **TC-012749** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012749.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012749.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012749.step2.void.json`
  - **TC-012750** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012750.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012750.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012750.step2.timeout-reversal.json`
  - **TC-012751** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012751.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012751.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012751.step2.split-tender.json`
  - **TC-012752** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012752.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012752.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012752.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012752.step3.purchase.json`
  - **TC-012753** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012753.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012753.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012753.step2.timeout-reversal.json`
  - **TC-012754** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012754.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012754.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012754.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012754.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012754.step4.timeout-reversal.json`
  - **TC-012755** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012755.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012755.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012755.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012755.step3.totals.json`
  - **TC-012756** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012756.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012756.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012756.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012756.step3.totals.json`
  - **TC-012757** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012757.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012757.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012757.step2.totals.json`
  - **TC-012759** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012759.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012760** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012760.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012762** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-012762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012762.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012621** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012622** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012622.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012624** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012624.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012625** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012625.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012626** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012626.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012628** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012628.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012629** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012629.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012633** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012633.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012634** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012634.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012635** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012635.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012636** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012636.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012637** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012637.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012639** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012639.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012640** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012640.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012641** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012641.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012641.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012641.step2.reversal.json`
  - **TC-012642** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012642.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012642.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012642.step2.timeout-reversal.json`
  - **TC-012643** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012643.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012643.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012643.step2.void.json`
  - **TC-012644** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012644.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012644.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012644.step2.timeout-reversal.json`
  - **TC-012645** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012645.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012645.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012645.step2.split-tender.json`
  - **TC-012646** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012646.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012646.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012646.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012646.step3.purchase.json`
  - **TC-012647** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012647.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012647.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012647.step2.timeout-reversal.json`
  - **TC-012648** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012648.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012648.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012648.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012648.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012648.step4.timeout-reversal.json`
  - **TC-012649** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012649.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012649.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012649.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012649.step3.totals.json`
  - **TC-012650** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012650.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012650.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012650.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012650.step3.totals.json`
  - **TC-012651** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012651.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012651.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012651.step2.totals.json`
  - **TC-012654** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012654.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012656** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012656.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012657** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012657.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012658** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012658.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012659** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012659.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012660** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012660.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012661** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe — TC-012661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012661.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012695** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012695.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012696** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012696.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012698** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012698.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012699** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012699.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012700** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012700.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012702** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012702.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012703** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012703.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012707** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012707.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012708** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012708.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012709** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012709.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012710** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012710.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012712** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012712.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012713** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012713.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012713.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012713.step2.reversal.json`
  - **TC-012714** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012714.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012714.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012714.step2.timeout-reversal.json`
  - **TC-012715** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012715.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012715.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012715.step2.void.json`
  - **TC-012716** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012716.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012716.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012716.step2.timeout-reversal.json`
  - **TC-012717** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012717.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012717.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012717.step2.split-tender.json`
  - **TC-012718** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012718.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012718.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012718.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-012718.step3.purchase.json`
  - **TC-012719** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012719.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012719.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012719.step2.timeout-reversal.json`
  - **TC-012720** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012720.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012720.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012720.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012720.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012720.step4.timeout-reversal.json`
  - **TC-012721** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012721.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012721.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012721.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012721.step3.totals.json`
  - **TC-012722** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012722.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012722.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012722.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012722.step3.totals.json`
  - **TC-012723** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012723.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012723.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012723.step2.totals.json`
  - **TC-012725** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012725.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012726** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012726.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012728** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed — TC-012728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012728.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012769** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe — TC-012769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012769.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012770** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe — TC-012770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012770.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012771** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe — TC-012771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012771.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012771.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012771.step2.void-return.json`
  - **TC-012772** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe — TC-012772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012772.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012772.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012772.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012772.step3.totals.json`
  - **TC-012773** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe — TC-012773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012773.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012773.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012773.step2.totals.json`
  - **TC-012774** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe — TC-012774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012774.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012781** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012781.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012782** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012782.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012783** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012783.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012783.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012783.step2.void-return.json`
  - **TC-012784** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012784.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012784.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012784.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012784.step3.totals.json`
  - **TC-012785** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012785.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012785.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012785.step2.totals.json`
  - **TC-012786** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012786.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012803** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device — TC-012803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012803.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012763** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe — TC-012763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012763.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012764** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe — TC-012764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012764.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012765** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe — TC-012765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012765.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012765.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012765.step2.void-return.json`
  - **TC-012766** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe — TC-012766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012766.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012766.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012766.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012766.step3.totals.json`
  - **TC-012767** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe — TC-012767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012767.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012767.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012767.step2.totals.json`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012775** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed — TC-012775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012775.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012776** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed — TC-012776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012776.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012777** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed — TC-012777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012777.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012777.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012777.step2.void-return.json`
  - **TC-012778** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed — TC-012778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012778.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012778.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-012778.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012778.step3.totals.json`
  - **TC-012779** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed — TC-012779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012779.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-012779.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012779.step2.totals.json`
  - **TC-012780** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed — TC-012780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012780.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
