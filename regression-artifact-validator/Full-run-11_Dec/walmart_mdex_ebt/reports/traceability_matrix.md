# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-d194018106` · Filter `full-atl105` · Selection `{"network": ["WALMART_MDEX"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:32:02.101855+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:32:04.247443+00:00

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
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016769 |  | PASS | test_data/TD-TC-016769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016770 |  | PASS | test_data/TD-TC-016770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016771 |  | PASS | step 1: test_data/TD-TC-016771.step1.balance-inquiry.json; step 2: test_data/TD-TC-016771.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016772 |  | PASS | test_data/TD-TC-016772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016777 |  | PASS | test_data/TD-TC-016777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016778 |  | PASS | test_data/TD-TC-016778.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016779 |  | PASS | step 1: test_data/TD-TC-016779.step1.balance-inquiry.json; step 2: test_data/TD-TC-016779.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016780 |  | PASS | test_data/TD-TC-016780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016765 |  | PASS | test_data/TD-TC-016765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016766 |  | PASS | test_data/TD-TC-016766.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016767 |  | PASS | step 1: test_data/TD-TC-016767.step1.balance-inquiry.json; step 2: test_data/TD-TC-016767.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016773 |  | PASS | test_data/TD-TC-016773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016774 |  | PASS | test_data/TD-TC-016774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016775 |  | PASS | step 1: test_data/TD-TC-016775.step1.balance-inquiry.json; step 2: test_data/TD-TC-016775.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016776 |  | PASS | test_data/TD-TC-016776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016640 |  | PASS | test_data/TD-TC-016640.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016641 |  | PASS | test_data/TD-TC-016641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016643 |  | PASS | test_data/TD-TC-016643.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016644 |  | PASS | test_data/TD-TC-016644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016645 |  | PASS | test_data/TD-TC-016645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016647 |  | PASS | test_data/TD-TC-016647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016648 |  | PASS | test_data/TD-TC-016648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016652 |  | PASS | test_data/TD-TC-016652.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016653 |  | PASS | test_data/TD-TC-016653.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016654 |  | PASS | test_data/TD-TC-016654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016655 |  | PASS | test_data/TD-TC-016655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016657 |  | PASS | step 1: test_data/TD-TC-016657.step1.purchase.json; step 2: test_data/TD-TC-016657.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016658 |  | PASS | step 1: test_data/TD-TC-016658.step1.purchase.json; step 2: test_data/TD-TC-016658.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016659 |  | PASS | step 1: test_data/TD-TC-016659.step1.purchase.json; step 2: test_data/TD-TC-016659.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016660 |  | PASS | step 1: test_data/TD-TC-016660.step1.purchase.json; step 2: test_data/TD-TC-016660.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016661 |  | PASS | step 1: test_data/TD-TC-016661.step1.purchase.json; step 2: test_data/TD-TC-016661.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016662 |  | PASS | step 1: test_data/TD-TC-016662.step1.purchase.json; step 2: test_data/TD-TC-016662.step2.timeout-reversal.json; step 3: test_data/TD-TC-016662.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016663 |  | PASS | step 1: test_data/TD-TC-016663.step1.purchase.json; step 2: test_data/TD-TC-016663.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016664 |  | PASS | step 1: test_data/TD-TC-016664.step1.purchase.json; step 2: test_data/TD-TC-016664.step2.timeout-reversal.json; step 3: test_data/TD-TC-016664.step3.timeout-reversal.json; step 4: test_data/TD-TC-016664.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016665 |  | PASS | step 1: test_data/TD-TC-016665.step1.purchase.json; step 2: test_data/TD-TC-016665.step2.reversal.json; step 3: test_data/TD-TC-016665.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016666 |  | PASS | step 1: test_data/TD-TC-016666.step1.purchase.json; step 2: test_data/TD-TC-016666.step2.timeout-reversal.json; step 3: test_data/TD-TC-016666.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016667 |  | PASS | step 1: test_data/TD-TC-016667.step1.purchase.json; step 2: test_data/TD-TC-016667.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016669 |  | PASS | test_data/TD-TC-016669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016670 |  | PASS | test_data/TD-TC-016670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016672 |  | PASS | test_data/TD-TC-016672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016707 |  | PASS | test_data/TD-TC-016707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016708 |  | PASS | test_data/TD-TC-016708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016710 |  | PASS | test_data/TD-TC-016710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016711 |  | PASS | test_data/TD-TC-016711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016712 |  | PASS | test_data/TD-TC-016712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016714 |  | PASS | test_data/TD-TC-016714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016715 |  | PASS | test_data/TD-TC-016715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016719 |  | PASS | test_data/TD-TC-016719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016720 |  | PASS | test_data/TD-TC-016720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016721 |  | PASS | test_data/TD-TC-016721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016722 |  | PASS | test_data/TD-TC-016722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016724 |  | PASS | test_data/TD-TC-016724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016725 |  | PASS | step 1: test_data/TD-TC-016725.step1.purchase.json; step 2: test_data/TD-TC-016725.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016726 |  | PASS | step 1: test_data/TD-TC-016726.step1.purchase.json; step 2: test_data/TD-TC-016726.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016727 |  | PASS | step 1: test_data/TD-TC-016727.step1.purchase.json; step 2: test_data/TD-TC-016727.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016728 |  | PASS | step 1: test_data/TD-TC-016728.step1.purchase.json; step 2: test_data/TD-TC-016728.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016729 |  | PASS | step 1: test_data/TD-TC-016729.step1.purchase.json; step 2: test_data/TD-TC-016729.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016730 |  | PASS | step 1: test_data/TD-TC-016730.step1.purchase.json; step 2: test_data/TD-TC-016730.step2.timeout-reversal.json; step 3: test_data/TD-TC-016730.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016731 |  | PASS | step 1: test_data/TD-TC-016731.step1.purchase.json; step 2: test_data/TD-TC-016731.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016732 |  | PASS | step 1: test_data/TD-TC-016732.step1.purchase.json; step 2: test_data/TD-TC-016732.step2.timeout-reversal.json; step 3: test_data/TD-TC-016732.step3.timeout-reversal.json; step 4: test_data/TD-TC-016732.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016733 |  | PASS | step 1: test_data/TD-TC-016733.step1.purchase.json; step 2: test_data/TD-TC-016733.step2.reversal.json; step 3: test_data/TD-TC-016733.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016734 |  | PASS | step 1: test_data/TD-TC-016734.step1.purchase.json; step 2: test_data/TD-TC-016734.step2.timeout-reversal.json; step 3: test_data/TD-TC-016734.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016735 |  | PASS | step 1: test_data/TD-TC-016735.step1.purchase.json; step 2: test_data/TD-TC-016735.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016737 |  | PASS | test_data/TD-TC-016737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016738 |  | PASS | test_data/TD-TC-016738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016740 |  | PASS | test_data/TD-TC-016740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016599 |  | PASS | test_data/TD-TC-016599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016600 |  | PASS | test_data/TD-TC-016600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016602 |  | PASS | test_data/TD-TC-016602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016603 |  | PASS | test_data/TD-TC-016603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016604 |  | PASS | test_data/TD-TC-016604.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016606 |  | PASS | test_data/TD-TC-016606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016607 |  | PASS | test_data/TD-TC-016607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016611 |  | PASS | test_data/TD-TC-016611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016612 |  | PASS | test_data/TD-TC-016612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016613 |  | PASS | test_data/TD-TC-016613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016614 |  | PASS | test_data/TD-TC-016614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016615 |  | PASS | test_data/TD-TC-016615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016617 |  | PASS | test_data/TD-TC-016617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016618 |  | PASS | test_data/TD-TC-016618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016619 |  | PASS | step 1: test_data/TD-TC-016619.step1.purchase.json; step 2: test_data/TD-TC-016619.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016620 |  | PASS | step 1: test_data/TD-TC-016620.step1.purchase.json; step 2: test_data/TD-TC-016620.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016621 |  | PASS | step 1: test_data/TD-TC-016621.step1.purchase.json; step 2: test_data/TD-TC-016621.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016622 |  | PASS | step 1: test_data/TD-TC-016622.step1.purchase.json; step 2: test_data/TD-TC-016622.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016623 |  | PASS | step 1: test_data/TD-TC-016623.step1.purchase.json; step 2: test_data/TD-TC-016623.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016624 |  | PASS | step 1: test_data/TD-TC-016624.step1.purchase.json; step 2: test_data/TD-TC-016624.step2.timeout-reversal.json; step 3: test_data/TD-TC-016624.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016625 |  | PASS | step 1: test_data/TD-TC-016625.step1.purchase.json; step 2: test_data/TD-TC-016625.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016626 |  | PASS | step 1: test_data/TD-TC-016626.step1.purchase.json; step 2: test_data/TD-TC-016626.step2.timeout-reversal.json; step 3: test_data/TD-TC-016626.step3.timeout-reversal.json; step 4: test_data/TD-TC-016626.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016627 |  | PASS | step 1: test_data/TD-TC-016627.step1.purchase.json; step 2: test_data/TD-TC-016627.step2.reversal.json; step 3: test_data/TD-TC-016627.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016628 |  | PASS | step 1: test_data/TD-TC-016628.step1.purchase.json; step 2: test_data/TD-TC-016628.step2.timeout-reversal.json; step 3: test_data/TD-TC-016628.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016629 |  | PASS | step 1: test_data/TD-TC-016629.step1.purchase.json; step 2: test_data/TD-TC-016629.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016632 |  | PASS | test_data/TD-TC-016632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016634 |  | PASS | test_data/TD-TC-016634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016635 |  | PASS | test_data/TD-TC-016635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016636 |  | PASS | test_data/TD-TC-016636.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016637 |  | PASS | test_data/TD-TC-016637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016638 |  | PASS | test_data/TD-TC-016638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016639 |  | PASS | test_data/TD-TC-016639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016673 |  | PASS | test_data/TD-TC-016673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016674 |  | PASS | test_data/TD-TC-016674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016676 |  | PASS | test_data/TD-TC-016676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016677 |  | PASS | test_data/TD-TC-016677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016678 |  | PASS | test_data/TD-TC-016678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016680 |  | PASS | test_data/TD-TC-016680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016681 |  | PASS | test_data/TD-TC-016681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016685 |  | PASS | test_data/TD-TC-016685.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016686 |  | PASS | test_data/TD-TC-016686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016687 |  | PASS | test_data/TD-TC-016687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016688 |  | PASS | test_data/TD-TC-016688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016690 |  | PASS | test_data/TD-TC-016690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016691 |  | PASS | step 1: test_data/TD-TC-016691.step1.purchase.json; step 2: test_data/TD-TC-016691.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016692 |  | PASS | step 1: test_data/TD-TC-016692.step1.purchase.json; step 2: test_data/TD-TC-016692.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016693 |  | PASS | step 1: test_data/TD-TC-016693.step1.purchase.json; step 2: test_data/TD-TC-016693.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016694 |  | PASS | step 1: test_data/TD-TC-016694.step1.purchase.json; step 2: test_data/TD-TC-016694.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016695 |  | PASS | step 1: test_data/TD-TC-016695.step1.purchase.json; step 2: test_data/TD-TC-016695.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016696 |  | PASS | step 1: test_data/TD-TC-016696.step1.purchase.json; step 2: test_data/TD-TC-016696.step2.timeout-reversal.json; step 3: test_data/TD-TC-016696.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016697 |  | PASS | step 1: test_data/TD-TC-016697.step1.purchase.json; step 2: test_data/TD-TC-016697.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016698 |  | PASS | step 1: test_data/TD-TC-016698.step1.purchase.json; step 2: test_data/TD-TC-016698.step2.timeout-reversal.json; step 3: test_data/TD-TC-016698.step3.timeout-reversal.json; step 4: test_data/TD-TC-016698.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016699 |  | PASS | step 1: test_data/TD-TC-016699.step1.purchase.json; step 2: test_data/TD-TC-016699.step2.reversal.json; step 3: test_data/TD-TC-016699.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016700 |  | PASS | step 1: test_data/TD-TC-016700.step1.purchase.json; step 2: test_data/TD-TC-016700.step2.timeout-reversal.json; step 3: test_data/TD-TC-016700.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016701 |  | PASS | step 1: test_data/TD-TC-016701.step1.purchase.json; step 2: test_data/TD-TC-016701.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016703 |  | PASS | test_data/TD-TC-016703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016704 |  | PASS | test_data/TD-TC-016704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL | business_scenario | request | TC-016706 |  | PASS | test_data/TD-TC-016706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016747 |  | PASS | test_data/TD-TC-016747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016748 |  | PASS | test_data/TD-TC-016748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016749 |  | PASS | step 1: test_data/TD-TC-016749.step1.return.json; step 2: test_data/TD-TC-016749.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016750 |  | PASS | step 1: test_data/TD-TC-016750.step1.return.json; step 2: test_data/TD-TC-016750.step2.void-return.json; step 3: test_data/TD-TC-016750.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016751 |  | PASS | step 1: test_data/TD-TC-016751.step1.return.json; step 2: test_data/TD-TC-016751.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016752 |  | PASS | test_data/TD-TC-016752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016759 |  | PASS | test_data/TD-TC-016759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016760 |  | PASS | test_data/TD-TC-016760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016761 |  | PASS | step 1: test_data/TD-TC-016761.step1.return.json; step 2: test_data/TD-TC-016761.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016762 |  | PASS | step 1: test_data/TD-TC-016762.step1.return.json; step 2: test_data/TD-TC-016762.step2.void-return.json; step 3: test_data/TD-TC-016762.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016763 |  | PASS | step 1: test_data/TD-TC-016763.step1.return.json; step 2: test_data/TD-TC-016763.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016764 |  | PASS | test_data/TD-TC-016764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016781 |  | PASS | test_data/TD-TC-016781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE | business_scenario | request | TC-016741 |  | PASS | test_data/TD-TC-016741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE | business_scenario | request | TC-016742 |  | PASS | test_data/TD-TC-016742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE | business_scenario | request | TC-016743 |  | PASS | step 1: test_data/TD-TC-016743.step1.return.json; step 2: test_data/TD-TC-016743.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE | business_scenario | request | TC-016744 |  | PASS | step 1: test_data/TD-TC-016744.step1.return.json; step 2: test_data/TD-TC-016744.step2.void-return.json; step 3: test_data/TD-TC-016744.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE | business_scenario | request | TC-016745 |  | PASS | step 1: test_data/TD-TC-016745.step1.return.json; step 2: test_data/TD-TC-016745.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL | business_scenario | request | TC-016753 |  | PASS | test_data/TD-TC-016753.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL | business_scenario | request | TC-016754 |  | PASS | test_data/TD-TC-016754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL | business_scenario | request | TC-016755 |  | PASS | step 1: test_data/TD-TC-016755.step1.return.json; step 2: test_data/TD-TC-016755.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL | business_scenario | request | TC-016756 |  | PASS | step 1: test_data/TD-TC-016756.step1.return.json; step 2: test_data/TD-TC-016756.step2.void-return.json; step 3: test_data/TD-TC-016756.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL | business_scenario | request | TC-016757 |  | PASS | step 1: test_data/TD-TC-016757.step1.return.json; step 2: test_data/TD-TC-016757.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL | business_scenario | request | TC-016758 |  | PASS | test_data/TD-TC-016758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6645A43D | BUYPASS ATL105 Walmart MDEX EBT | TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-6645A43D — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Walmart MDEX EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016769** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016769.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016770** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016770.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016771** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016771.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016771.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016771.step2.totals.json`
  - **TC-016772** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016772.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016777** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016777.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016778** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016778.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016779** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016779.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016779.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016779.step2.totals.json`
  - **TC-016780** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016780.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016765** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe — TC-016765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016765.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016766** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe — TC-016766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016766.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016767** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe — TC-016767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016767.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016767.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016767.step2.totals.json`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016773** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed — TC-016773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016773.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016774** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed — TC-016774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016774.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016775** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed — TC-016775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016775.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016775.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016775.step2.totals.json`
  - **TC-016776** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed — TC-016776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016776.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016640** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016640.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016641** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016641.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016643** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016643.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016644** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016644.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016645** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016645.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016647** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016647.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016648** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016648.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016652** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016652.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016653** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016653.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016654** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016654.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016655** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016655.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016657** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016657.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016657.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016657.step2.reversal.json`
  - **TC-016658** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016658.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016658.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016658.step2.timeout-reversal.json`
  - **TC-016659** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016659.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016659.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016659.step2.void.json`
  - **TC-016660** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016660.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016660.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016660.step2.timeout-reversal.json`
  - **TC-016661** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016661.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016661.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016661.step2.split-tender.json`
  - **TC-016662** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016662.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016662.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016662.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016662.step3.purchase.json`
  - **TC-016663** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016663.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016663.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016663.step2.timeout-reversal.json`
  - **TC-016664** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016664.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016664.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016664.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016664.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016664.step4.timeout-reversal.json`
  - **TC-016665** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016665.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016665.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016665.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016665.step3.totals.json`
  - **TC-016666** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016666.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016666.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016666.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016666.step3.totals.json`
  - **TC-016667** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016667.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016667.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016667.step2.totals.json`
  - **TC-016669** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016669.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016670** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016670.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016672** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016672.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016707** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016707.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016708** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016708.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016710** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016710.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016711** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016711.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016712** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016712.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016714** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016714.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016715** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016715.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016719** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016719.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016720** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016720.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016721** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016721.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016722** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016722.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016724** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016724.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016725** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016725.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016725.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016725.step2.reversal.json`
  - **TC-016726** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016726.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016726.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016726.step2.timeout-reversal.json`
  - **TC-016727** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016727.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016727.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016727.step2.void.json`
  - **TC-016728** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016728.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016728.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016728.step2.timeout-reversal.json`
  - **TC-016729** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016729.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016729.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016729.step2.split-tender.json`
  - **TC-016730** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016730.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016730.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016730.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016730.step3.purchase.json`
  - **TC-016731** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016731.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016731.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016731.step2.timeout-reversal.json`
  - **TC-016732** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016732.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016732.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016732.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016732.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016732.step4.timeout-reversal.json`
  - **TC-016733** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016733.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016733.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016733.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016733.step3.totals.json`
  - **TC-016734** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016734.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016734.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016734.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016734.step3.totals.json`
  - **TC-016735** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016735.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016735.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016735.step2.totals.json`
  - **TC-016737** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016737.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016738** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016738.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016740** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016740.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016599** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016599.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016600** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016600.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016602** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016602.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016603** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016603.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016604** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016604.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016606** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016606.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016607** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016607.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016611** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016611.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016612** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016612.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016613** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016613.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016614** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016614.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016615** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016615.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016617** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016617.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016618** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016618.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016619** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016619.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016619.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016619.step2.reversal.json`
  - **TC-016620** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016620.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016620.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016620.step2.timeout-reversal.json`
  - **TC-016621** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016621.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016621.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016621.step2.void.json`
  - **TC-016622** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016622.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016622.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016622.step2.timeout-reversal.json`
  - **TC-016623** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016623.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016623.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016623.step2.split-tender.json`
  - **TC-016624** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016624.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016624.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016624.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016624.step3.purchase.json`
  - **TC-016625** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016625.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016625.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016625.step2.timeout-reversal.json`
  - **TC-016626** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016626.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016626.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016626.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016626.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016626.step4.timeout-reversal.json`
  - **TC-016627** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016627.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016627.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016627.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016627.step3.totals.json`
  - **TC-016628** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016628.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016628.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016628.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016628.step3.totals.json`
  - **TC-016629** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016629.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016629.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016629.step2.totals.json`
  - **TC-016632** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016632.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016634** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016634.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016635** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016635.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016636** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016636.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016637** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016637.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016638** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016638.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016639** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe — TC-016639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016639.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016673** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016673.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016674** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016674.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016676** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016676.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016677** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016677.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016678** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016678.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016680** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016680.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016681** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016681.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016685** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016685.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016686** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016686.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016687** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016687.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016688** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016688.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016690** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016690.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016691** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016691.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016691.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016691.step2.reversal.json`
  - **TC-016692** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016692.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016692.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016692.step2.timeout-reversal.json`
  - **TC-016693** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016693.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016693.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016693.step2.void.json`
  - **TC-016694** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016694.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016694.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016694.step2.timeout-reversal.json`
  - **TC-016695** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016695.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016695.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016695.step2.split-tender.json`
  - **TC-016696** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016696.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016696.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016696.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016696.step3.purchase.json`
  - **TC-016697** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016697.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016697.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016697.step2.timeout-reversal.json`
  - **TC-016698** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016698.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016698.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016698.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016698.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016698.step4.timeout-reversal.json`
  - **TC-016699** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016699.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016699.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016699.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016699.step3.totals.json`
  - **TC-016700** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016700.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016700.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016700.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016700.step3.totals.json`
  - **TC-016701** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016701.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016701.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016701.step2.totals.json`
  - **TC-016703** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016703.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016704** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016704.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016706** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed — TC-016706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016706.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016747** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe — TC-016747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016747.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016748** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe — TC-016748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016748.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016749** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe — TC-016749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016749.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016749.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016749.step2.void-return.json`
  - **TC-016750** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe — TC-016750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016750.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016750.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016750.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016750.step3.totals.json`
  - **TC-016751** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe — TC-016751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016751.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016751.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016751.step2.totals.json`
  - **TC-016752** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe — TC-016752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016752.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016759** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016759.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016760** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016760.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016761** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016761.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016761.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016761.step2.void-return.json`
  - **TC-016762** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016762.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016762.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016762.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016762.step3.totals.json`
  - **TC-016763** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016763.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016763.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016763.step2.totals.json`
  - **TC-016764** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016764.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016781** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016781.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016741** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe — TC-016741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016741.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016742** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe — TC-016742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016742.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016743** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe — TC-016743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016743.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016743.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016743.step2.void-return.json`
  - **TC-016744** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe — TC-016744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016744.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016744.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016744.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016744.step3.totals.json`
  - **TC-016745** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe — TC-016745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016745.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016745.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016745.step2.totals.json`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016753** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed — TC-016753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016753.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016754** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed — TC-016754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016754.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016755** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed — TC-016755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016755.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016755.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016755.step2.void-return.json`
  - **TC-016756** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed — TC-016756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016756.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016756.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016756.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016756.step3.totals.json`
  - **TC-016757** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed — TC-016757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016757.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016757.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016757.step2.totals.json`
  - **TC-016758** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed — TC-016758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016758.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-WALMART_MDEX-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Walmart MDEX EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
