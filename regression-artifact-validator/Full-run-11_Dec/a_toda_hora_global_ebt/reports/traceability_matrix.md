# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-42e84be46d` · Filter `full-atl105` · Selection `{"network": ["A_TODA_HORA_GLOBAL"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:58:02.104463+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:58:03.507059+00:00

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
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019765 |  | PASS | test_data/TD-TC-019765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019766 |  | PASS | test_data/TD-TC-019766.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019767 |  | PASS | step 1: test_data/TD-TC-019767.step1.balance-inquiry.json; step 2: test_data/TD-TC-019767.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019768 |  | PASS | test_data/TD-TC-019768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019773 |  | PASS | test_data/TD-TC-019773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019774 |  | PASS | test_data/TD-TC-019774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019775 |  | PASS | step 1: test_data/TD-TC-019775.step1.balance-inquiry.json; step 2: test_data/TD-TC-019775.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019776 |  | PASS | test_data/TD-TC-019776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019761 |  | PASS | test_data/TD-TC-019761.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019762 |  | PASS | test_data/TD-TC-019762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019763 |  | PASS | step 1: test_data/TD-TC-019763.step1.balance-inquiry.json; step 2: test_data/TD-TC-019763.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019769 |  | PASS | test_data/TD-TC-019769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019770 |  | PASS | test_data/TD-TC-019770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019771 |  | PASS | step 1: test_data/TD-TC-019771.step1.balance-inquiry.json; step 2: test_data/TD-TC-019771.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019772 |  | PASS | test_data/TD-TC-019772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019636 |  | PASS | test_data/TD-TC-019636.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019637 |  | PASS | test_data/TD-TC-019637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019639 |  | PASS | test_data/TD-TC-019639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019640 |  | PASS | test_data/TD-TC-019640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019641 |  | PASS | test_data/TD-TC-019641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019643 |  | PASS | test_data/TD-TC-019643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019644 |  | PASS | test_data/TD-TC-019644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019648 |  | PASS | test_data/TD-TC-019648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019649 |  | PASS | test_data/TD-TC-019649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019650 |  | PASS | test_data/TD-TC-019650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019651 |  | PASS | test_data/TD-TC-019651.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019653 |  | PASS | step 1: test_data/TD-TC-019653.step1.purchase.json; step 2: test_data/TD-TC-019653.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019654 |  | PASS | step 1: test_data/TD-TC-019654.step1.purchase.json; step 2: test_data/TD-TC-019654.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019655 |  | PASS | step 1: test_data/TD-TC-019655.step1.purchase.json; step 2: test_data/TD-TC-019655.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019656 |  | PASS | step 1: test_data/TD-TC-019656.step1.purchase.json; step 2: test_data/TD-TC-019656.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019657 |  | PASS | step 1: test_data/TD-TC-019657.step1.purchase.json; step 2: test_data/TD-TC-019657.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019658 |  | PASS | step 1: test_data/TD-TC-019658.step1.purchase.json; step 2: test_data/TD-TC-019658.step2.timeout-reversal.json; step 3: test_data/TD-TC-019658.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019659 |  | PASS | step 1: test_data/TD-TC-019659.step1.purchase.json; step 2: test_data/TD-TC-019659.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019660 |  | PASS | step 1: test_data/TD-TC-019660.step1.purchase.json; step 2: test_data/TD-TC-019660.step2.timeout-reversal.json; step 3: test_data/TD-TC-019660.step3.timeout-reversal.json; step 4: test_data/TD-TC-019660.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019661 |  | PASS | step 1: test_data/TD-TC-019661.step1.purchase.json; step 2: test_data/TD-TC-019661.step2.reversal.json; step 3: test_data/TD-TC-019661.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019662 |  | PASS | step 1: test_data/TD-TC-019662.step1.purchase.json; step 2: test_data/TD-TC-019662.step2.timeout-reversal.json; step 3: test_data/TD-TC-019662.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019663 |  | PASS | step 1: test_data/TD-TC-019663.step1.purchase.json; step 2: test_data/TD-TC-019663.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019665 |  | PASS | test_data/TD-TC-019665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019666 |  | PASS | test_data/TD-TC-019666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019668 |  | PASS | test_data/TD-TC-019668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019703 |  | PASS | test_data/TD-TC-019703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019704 |  | PASS | test_data/TD-TC-019704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019706 |  | PASS | test_data/TD-TC-019706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019707 |  | PASS | test_data/TD-TC-019707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019708 |  | PASS | test_data/TD-TC-019708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019710 |  | PASS | test_data/TD-TC-019710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019711 |  | PASS | test_data/TD-TC-019711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019715 |  | PASS | test_data/TD-TC-019715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019716 |  | PASS | test_data/TD-TC-019716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019717 |  | PASS | test_data/TD-TC-019717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019718 |  | PASS | test_data/TD-TC-019718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019720 |  | PASS | test_data/TD-TC-019720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019721 |  | PASS | step 1: test_data/TD-TC-019721.step1.purchase.json; step 2: test_data/TD-TC-019721.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019722 |  | PASS | step 1: test_data/TD-TC-019722.step1.purchase.json; step 2: test_data/TD-TC-019722.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019723 |  | PASS | step 1: test_data/TD-TC-019723.step1.purchase.json; step 2: test_data/TD-TC-019723.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019724 |  | PASS | step 1: test_data/TD-TC-019724.step1.purchase.json; step 2: test_data/TD-TC-019724.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019725 |  | PASS | step 1: test_data/TD-TC-019725.step1.purchase.json; step 2: test_data/TD-TC-019725.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019726 |  | PASS | step 1: test_data/TD-TC-019726.step1.purchase.json; step 2: test_data/TD-TC-019726.step2.timeout-reversal.json; step 3: test_data/TD-TC-019726.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019727 |  | PASS | step 1: test_data/TD-TC-019727.step1.purchase.json; step 2: test_data/TD-TC-019727.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019728 |  | PASS | step 1: test_data/TD-TC-019728.step1.purchase.json; step 2: test_data/TD-TC-019728.step2.timeout-reversal.json; step 3: test_data/TD-TC-019728.step3.timeout-reversal.json; step 4: test_data/TD-TC-019728.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019729 |  | PASS | step 1: test_data/TD-TC-019729.step1.purchase.json; step 2: test_data/TD-TC-019729.step2.reversal.json; step 3: test_data/TD-TC-019729.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019730 |  | PASS | step 1: test_data/TD-TC-019730.step1.purchase.json; step 2: test_data/TD-TC-019730.step2.timeout-reversal.json; step 3: test_data/TD-TC-019730.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019731 |  | PASS | step 1: test_data/TD-TC-019731.step1.purchase.json; step 2: test_data/TD-TC-019731.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019733 |  | PASS | test_data/TD-TC-019733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019734 |  | PASS | test_data/TD-TC-019734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019736 |  | PASS | test_data/TD-TC-019736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019595 |  | PASS | test_data/TD-TC-019595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019596 |  | PASS | test_data/TD-TC-019596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019598 |  | PASS | test_data/TD-TC-019598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019599 |  | PASS | test_data/TD-TC-019599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019600 |  | PASS | test_data/TD-TC-019600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019602 |  | PASS | test_data/TD-TC-019602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019603 |  | PASS | test_data/TD-TC-019603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019607 |  | PASS | test_data/TD-TC-019607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019608 |  | PASS | test_data/TD-TC-019608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019609 |  | PASS | test_data/TD-TC-019609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019610 |  | PASS | test_data/TD-TC-019610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019611 |  | PASS | test_data/TD-TC-019611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019613 |  | PASS | test_data/TD-TC-019613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019614 |  | PASS | test_data/TD-TC-019614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019615 |  | PASS | step 1: test_data/TD-TC-019615.step1.purchase.json; step 2: test_data/TD-TC-019615.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019616 |  | PASS | step 1: test_data/TD-TC-019616.step1.purchase.json; step 2: test_data/TD-TC-019616.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019617 |  | PASS | step 1: test_data/TD-TC-019617.step1.purchase.json; step 2: test_data/TD-TC-019617.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019618 |  | PASS | step 1: test_data/TD-TC-019618.step1.purchase.json; step 2: test_data/TD-TC-019618.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019619 |  | PASS | step 1: test_data/TD-TC-019619.step1.purchase.json; step 2: test_data/TD-TC-019619.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019620 |  | PASS | step 1: test_data/TD-TC-019620.step1.purchase.json; step 2: test_data/TD-TC-019620.step2.timeout-reversal.json; step 3: test_data/TD-TC-019620.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019621 |  | PASS | step 1: test_data/TD-TC-019621.step1.purchase.json; step 2: test_data/TD-TC-019621.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019622 |  | PASS | step 1: test_data/TD-TC-019622.step1.purchase.json; step 2: test_data/TD-TC-019622.step2.timeout-reversal.json; step 3: test_data/TD-TC-019622.step3.timeout-reversal.json; step 4: test_data/TD-TC-019622.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019623 |  | PASS | step 1: test_data/TD-TC-019623.step1.purchase.json; step 2: test_data/TD-TC-019623.step2.reversal.json; step 3: test_data/TD-TC-019623.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019624 |  | PASS | step 1: test_data/TD-TC-019624.step1.purchase.json; step 2: test_data/TD-TC-019624.step2.timeout-reversal.json; step 3: test_data/TD-TC-019624.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019625 |  | PASS | step 1: test_data/TD-TC-019625.step1.purchase.json; step 2: test_data/TD-TC-019625.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019628 |  | PASS | test_data/TD-TC-019628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019630 |  | PASS | test_data/TD-TC-019630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019631 |  | PASS | test_data/TD-TC-019631.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019632 |  | PASS | test_data/TD-TC-019632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019633 |  | PASS | test_data/TD-TC-019633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019634 |  | PASS | test_data/TD-TC-019634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019635 |  | PASS | test_data/TD-TC-019635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019669 |  | PASS | test_data/TD-TC-019669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019670 |  | PASS | test_data/TD-TC-019670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019672 |  | PASS | test_data/TD-TC-019672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019673 |  | PASS | test_data/TD-TC-019673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019674 |  | PASS | test_data/TD-TC-019674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019676 |  | PASS | test_data/TD-TC-019676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019677 |  | PASS | test_data/TD-TC-019677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019681 |  | PASS | test_data/TD-TC-019681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019682 |  | PASS | test_data/TD-TC-019682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019683 |  | PASS | test_data/TD-TC-019683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019684 |  | PASS | test_data/TD-TC-019684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019686 |  | PASS | test_data/TD-TC-019686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019687 |  | PASS | step 1: test_data/TD-TC-019687.step1.purchase.json; step 2: test_data/TD-TC-019687.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019688 |  | PASS | step 1: test_data/TD-TC-019688.step1.purchase.json; step 2: test_data/TD-TC-019688.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019689 |  | PASS | step 1: test_data/TD-TC-019689.step1.purchase.json; step 2: test_data/TD-TC-019689.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019690 |  | PASS | step 1: test_data/TD-TC-019690.step1.purchase.json; step 2: test_data/TD-TC-019690.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019691 |  | PASS | step 1: test_data/TD-TC-019691.step1.purchase.json; step 2: test_data/TD-TC-019691.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019692 |  | PASS | step 1: test_data/TD-TC-019692.step1.purchase.json; step 2: test_data/TD-TC-019692.step2.timeout-reversal.json; step 3: test_data/TD-TC-019692.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019693 |  | PASS | step 1: test_data/TD-TC-019693.step1.purchase.json; step 2: test_data/TD-TC-019693.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019694 |  | PASS | step 1: test_data/TD-TC-019694.step1.purchase.json; step 2: test_data/TD-TC-019694.step2.timeout-reversal.json; step 3: test_data/TD-TC-019694.step3.timeout-reversal.json; step 4: test_data/TD-TC-019694.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019695 |  | PASS | step 1: test_data/TD-TC-019695.step1.purchase.json; step 2: test_data/TD-TC-019695.step2.reversal.json; step 3: test_data/TD-TC-019695.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019696 |  | PASS | step 1: test_data/TD-TC-019696.step1.purchase.json; step 2: test_data/TD-TC-019696.step2.timeout-reversal.json; step 3: test_data/TD-TC-019696.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019697 |  | PASS | step 1: test_data/TD-TC-019697.step1.purchase.json; step 2: test_data/TD-TC-019697.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019699 |  | PASS | test_data/TD-TC-019699.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019700 |  | PASS | test_data/TD-TC-019700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL | business_scenario | request | TC-019702 |  | PASS | test_data/TD-TC-019702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019743 |  | PASS | test_data/TD-TC-019743.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019744 |  | PASS | test_data/TD-TC-019744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019745 |  | PASS | step 1: test_data/TD-TC-019745.step1.return.json; step 2: test_data/TD-TC-019745.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019746 |  | PASS | step 1: test_data/TD-TC-019746.step1.return.json; step 2: test_data/TD-TC-019746.step2.void-return.json; step 3: test_data/TD-TC-019746.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019747 |  | PASS | step 1: test_data/TD-TC-019747.step1.return.json; step 2: test_data/TD-TC-019747.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019748 |  | PASS | test_data/TD-TC-019748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019755 |  | PASS | test_data/TD-TC-019755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019756 |  | PASS | test_data/TD-TC-019756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019757 |  | PASS | step 1: test_data/TD-TC-019757.step1.return.json; step 2: test_data/TD-TC-019757.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019758 |  | PASS | step 1: test_data/TD-TC-019758.step1.return.json; step 2: test_data/TD-TC-019758.step2.void-return.json; step 3: test_data/TD-TC-019758.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019759 |  | PASS | step 1: test_data/TD-TC-019759.step1.return.json; step 2: test_data/TD-TC-019759.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019760 |  | PASS | test_data/TD-TC-019760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019777 |  | PASS | test_data/TD-TC-019777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019737 |  | PASS | test_data/TD-TC-019737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019738 |  | PASS | test_data/TD-TC-019738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019739 |  | PASS | step 1: test_data/TD-TC-019739.step1.return.json; step 2: test_data/TD-TC-019739.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019740 |  | PASS | step 1: test_data/TD-TC-019740.step1.return.json; step 2: test_data/TD-TC-019740.step2.void-return.json; step 3: test_data/TD-TC-019740.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-019741 |  | PASS | step 1: test_data/TD-TC-019741.step1.return.json; step 2: test_data/TD-TC-019741.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL | business_scenario | request | TC-019749 |  | PASS | test_data/TD-TC-019749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL | business_scenario | request | TC-019750 |  | PASS | test_data/TD-TC-019750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL | business_scenario | request | TC-019751 |  | PASS | step 1: test_data/TD-TC-019751.step1.return.json; step 2: test_data/TD-TC-019751.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL | business_scenario | request | TC-019752 |  | PASS | step 1: test_data/TD-TC-019752.step1.return.json; step 2: test_data/TD-TC-019752.step2.void-return.json; step 3: test_data/TD-TC-019752.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL | business_scenario | request | TC-019753 |  | PASS | step 1: test_data/TD-TC-019753.step1.return.json; step 2: test_data/TD-TC-019753.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL | business_scenario | request | TC-019754 |  | PASS | test_data/TD-TC-019754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-25950D99 | BUYPASS ATL105 A Toda Hora Global EBT | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-25950D99 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 A Toda Hora Global EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019765** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019765.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019766** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019766.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019767** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019767.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019767.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019767.step2.totals.json`
  - **TC-019768** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019768.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019773** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019773.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019774** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019774.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019775** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019775.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019775.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019775.step2.totals.json`
  - **TC-019776** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019776.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019761** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe — TC-019761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019761.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019762** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe — TC-019762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019762.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019763** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe — TC-019763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019763.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019763.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019763.step2.totals.json`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019769** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed — TC-019769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019769.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019770** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed — TC-019770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019770.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019771** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed — TC-019771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019771.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019771.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019771.step2.totals.json`
  - **TC-019772** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed — TC-019772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019772.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019636** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019636.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019637** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019637.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019639** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019639.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019640** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019640.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019641** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019641.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019643** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019643.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019644** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019644.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019648** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019648.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019649** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019649.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019650** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019650.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019651** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019651.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019653** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019653.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019653.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019653.step2.reversal.json`
  - **TC-019654** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019654.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019654.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019654.step2.timeout-reversal.json`
  - **TC-019655** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019655.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019655.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019655.step2.void.json`
  - **TC-019656** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019656.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019656.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019656.step2.timeout-reversal.json`
  - **TC-019657** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019657.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019657.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019657.step2.split-tender.json`
  - **TC-019658** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019658.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019658.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019658.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019658.step3.purchase.json`
  - **TC-019659** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019659.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019659.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019659.step2.timeout-reversal.json`
  - **TC-019660** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019660.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019660.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019660.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019660.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019660.step4.timeout-reversal.json`
  - **TC-019661** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019661.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019661.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019661.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019661.step3.totals.json`
  - **TC-019662** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019662.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019662.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019662.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019662.step3.totals.json`
  - **TC-019663** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019663.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019663.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019663.step2.totals.json`
  - **TC-019665** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019665.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019666** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019666.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019668** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019668.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019703** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019703.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019704** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019704.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019706** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019706.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019707** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019707.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019708** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019708.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019710** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019710.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019711** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019711.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019715** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019715.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019716** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019716.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019717** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019717.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019718** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019718.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019720** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019720.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019721** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019721.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019721.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019721.step2.reversal.json`
  - **TC-019722** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019722.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019722.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019722.step2.timeout-reversal.json`
  - **TC-019723** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019723.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019723.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019723.step2.void.json`
  - **TC-019724** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019724.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019724.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019724.step2.timeout-reversal.json`
  - **TC-019725** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019725.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019725.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019725.step2.split-tender.json`
  - **TC-019726** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019726.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019726.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019726.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019726.step3.purchase.json`
  - **TC-019727** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019727.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019727.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019727.step2.timeout-reversal.json`
  - **TC-019728** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019728.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019728.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019728.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019728.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019728.step4.timeout-reversal.json`
  - **TC-019729** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019729.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019729.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019729.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019729.step3.totals.json`
  - **TC-019730** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019730.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019730.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019730.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019730.step3.totals.json`
  - **TC-019731** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019731.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019731.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019731.step2.totals.json`
  - **TC-019733** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019733.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019734** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019734.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019736** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019736.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019595** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019595.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019596** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019596.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019598** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019598.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019599** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019599.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019600** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019600.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019602** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019602.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019603** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019603.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019607** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019607.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019608** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019608.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019609** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019610** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019610.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019611** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019611.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019613** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019613.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019614** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019614.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019615** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019615.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019615.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019615.step2.reversal.json`
  - **TC-019616** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019616.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019616.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019616.step2.timeout-reversal.json`
  - **TC-019617** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019617.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019617.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019617.step2.void.json`
  - **TC-019618** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019618.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019618.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019618.step2.timeout-reversal.json`
  - **TC-019619** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019619.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019619.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019619.step2.split-tender.json`
  - **TC-019620** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019620.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019620.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019620.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019620.step3.purchase.json`
  - **TC-019621** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019621.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019621.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019621.step2.timeout-reversal.json`
  - **TC-019622** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019622.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019622.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019622.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019622.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019622.step4.timeout-reversal.json`
  - **TC-019623** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019623.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019623.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019623.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019623.step3.totals.json`
  - **TC-019624** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019624.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019624.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019624.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019624.step3.totals.json`
  - **TC-019625** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019625.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019625.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019625.step2.totals.json`
  - **TC-019628** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019628.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019630** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019630.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019631** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019631.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019632** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019632.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019633** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019633.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019634** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019634.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019635** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe — TC-019635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019635.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019669** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019669.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019670** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019670.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019672** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019672.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019673** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019673.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019674** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019674.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019676** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019676.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019677** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019677.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019681** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019681.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019682** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019682.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019683** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019683.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019684** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019684.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019686** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019686.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019687** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019687.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019687.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019687.step2.reversal.json`
  - **TC-019688** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019688.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019688.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019688.step2.timeout-reversal.json`
  - **TC-019689** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019689.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019689.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019689.step2.void.json`
  - **TC-019690** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019690.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019690.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019690.step2.timeout-reversal.json`
  - **TC-019691** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019691.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019691.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019691.step2.split-tender.json`
  - **TC-019692** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019692.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019692.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019692.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019692.step3.purchase.json`
  - **TC-019693** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019693.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019693.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019693.step2.timeout-reversal.json`
  - **TC-019694** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019694.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019694.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019694.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019694.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019694.step4.timeout-reversal.json`
  - **TC-019695** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019695.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019695.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019695.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019695.step3.totals.json`
  - **TC-019696** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019696.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019696.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019696.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019696.step3.totals.json`
  - **TC-019697** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019697.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019697.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019697.step2.totals.json`
  - **TC-019699** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019699.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019700** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019700.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019702** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed — TC-019702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019702.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019743** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe — TC-019743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019743.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019744** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe — TC-019744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019744.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019745** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe — TC-019745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019745.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019745.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019745.step2.void-return.json`
  - **TC-019746** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe — TC-019746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019746.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019746.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019746.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019746.step3.totals.json`
  - **TC-019747** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe — TC-019747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019747.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019747.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019747.step2.totals.json`
  - **TC-019748** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe — TC-019748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019748.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019755** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019755.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019756** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019756.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019757** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019757.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019757.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019757.step2.void-return.json`
  - **TC-019758** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019758.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019758.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019758.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019758.step3.totals.json`
  - **TC-019759** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019759.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019759.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019759.step2.totals.json`
  - **TC-019760** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019760.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019777** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019777.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019737** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe — TC-019737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019737.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019738** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe — TC-019738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019738.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019739** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe — TC-019739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019739.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019739.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019739.step2.void-return.json`
  - **TC-019740** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe — TC-019740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019740.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019740.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019740.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019740.step3.totals.json`
  - **TC-019741** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe — TC-019741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019741.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019741.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019741.step2.totals.json`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019749** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed — TC-019749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019749.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019750** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed — TC-019750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019750.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019751** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed — TC-019751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019751.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019751.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019751.step2.void-return.json`
  - **TC-019752** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed — TC-019752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019752.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019752.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019752.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019752.step3.totals.json`
  - **TC-019753** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed — TC-019753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019753.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019753.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019753.step2.totals.json`
  - **TC-019754** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed — TC-019754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019754.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
