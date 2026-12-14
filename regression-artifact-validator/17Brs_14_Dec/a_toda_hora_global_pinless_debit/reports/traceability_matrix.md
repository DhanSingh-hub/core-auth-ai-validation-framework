# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-c6bb059bc7` · Filter `pinless-cardtype-fix` · Selection `{"network": ["A_TODA_HORA_GLOBAL"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:31:44.405712+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:31:46.985865+00:00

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
| Total scenarios / test cases | 30 / 50 |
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
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052756 |  | PASS | test_data/TD-TC-052756.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052758 |  | PASS | test_data/TD-TC-052758.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052759 |  | PASS | test_data/TD-TC-052759.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052760 |  | PASS | test_data/TD-TC-052760.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052762 |  | PASS | test_data/TD-TC-052762.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052763 |  | PASS | test_data/TD-TC-052763.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052767 |  | PASS | step 1: test_data/TD-TC-052767.step1.purchase.json; step 2: test_data/TD-TC-052767.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052768 |  | PASS | step 1: test_data/TD-TC-052768.step1.purchase.json; step 2: test_data/TD-TC-052768.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052769 |  | PASS | step 1: test_data/TD-TC-052769.step1.purchase.json; step 2: test_data/TD-TC-052769.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052770 |  | PASS | step 1: test_data/TD-TC-052770.step1.purchase.json; step 2: test_data/TD-TC-052770.step2.timeout-reversal.json; step 3: test_data/TD-TC-052770.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052771 |  | PASS | step 1: test_data/TD-TC-052771.step1.purchase.json; step 2: test_data/TD-TC-052771.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052772 |  | PASS | step 1: test_data/TD-TC-052772.step1.purchase.json; step 2: test_data/TD-TC-052772.step2.timeout-reversal.json; step 3: test_data/TD-TC-052772.step3.timeout-reversal.json; step 4: test_data/TD-TC-052772.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052773 |  | PASS | step 1: test_data/TD-TC-052773.step1.purchase.json; step 2: test_data/TD-TC-052773.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052775 |  | PASS | test_data/TD-TC-052775.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052776 |  | PASS | test_data/TD-TC-052776.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052777 |  | PASS | test_data/TD-TC-052777.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052788 |  | PASS | test_data/TD-TC-052788.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052726 |  | PASS | test_data/TD-TC-052726.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052727 |  | PASS | test_data/TD-TC-052727.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052728 |  | PASS | test_data/TD-TC-052728.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052729 |  | PASS | test_data/TD-TC-052729.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052730 |  | PASS | test_data/TD-TC-052730.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052732 |  | PASS | test_data/TD-TC-052732.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052733 |  | PASS | test_data/TD-TC-052733.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052737 |  | PASS | test_data/TD-TC-052737.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052738 |  | PASS | test_data/TD-TC-052738.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052739 |  | PASS | test_data/TD-TC-052739.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052740 |  | PASS | step 1: test_data/TD-TC-052740.step1.purchase.json; step 2: test_data/TD-TC-052740.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052741 |  | PASS | step 1: test_data/TD-TC-052741.step1.purchase.json; step 2: test_data/TD-TC-052741.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052742 |  | PASS | step 1: test_data/TD-TC-052742.step1.purchase.json; step 2: test_data/TD-TC-052742.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052743 |  | PASS | step 1: test_data/TD-TC-052743.step1.purchase.json; step 2: test_data/TD-TC-052743.step2.timeout-reversal.json; step 3: test_data/TD-TC-052743.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052744 |  | PASS | step 1: test_data/TD-TC-052744.step1.purchase.json; step 2: test_data/TD-TC-052744.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052745 |  | PASS | step 1: test_data/TD-TC-052745.step1.purchase.json; step 2: test_data/TD-TC-052745.step2.timeout-reversal.json; step 3: test_data/TD-TC-052745.step3.timeout-reversal.json; step 4: test_data/TD-TC-052745.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052746 |  | PASS | step 1: test_data/TD-TC-052746.step1.purchase.json; step 2: test_data/TD-TC-052746.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052749 |  | PASS | test_data/TD-TC-052749.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052750 |  | PASS | test_data/TD-TC-052750.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052751 |  | PASS | test_data/TD-TC-052751.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052752 |  | PASS | test_data/TD-TC-052752.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052753 |  | PASS | test_data/TD-TC-052753.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052754 |  | PASS | test_data/TD-TC-052754.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052755 |  | PASS | test_data/TD-TC-052755.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052786 |  | PASS | test_data/TD-TC-052786.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052787 |  | PASS | test_data/TD-TC-052787.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052782 |  | PASS | test_data/TD-TC-052782.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052783 |  | PASS | step 1: test_data/TD-TC-052783.step1.return.json; step 2: test_data/TD-TC-052783.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052784 |  | PASS | test_data/TD-TC-052784.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-052778 |  | PASS | test_data/TD-TC-052778.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-052779 |  | PASS | step 1: test_data/TD-TC-052779.step1.return.json; step 2: test_data/TD-TC-052779.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-052781 |  | PASS | step 1: test_data/TD-TC-052781.step1.return.json; step 2: test_data/TD-TC-052781.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE | business_scenario | request | TC-052785 |  | PASS | test_data/TD-TC-052785.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B40C74CD | BUYPASS ATL105 A Toda Hora Global PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-B40C74CD — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 A Toda Hora Global PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052756** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052756.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052758** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052758.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052759** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052759.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052760** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052760.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052762** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052762.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052763** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052763.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052767** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052767.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052767.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052767.step2.timeout-reversal.json`
  - **TC-052768** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052768.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052768.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052768.step2.timeout-reversal.json`
  - **TC-052769** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052769.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052769.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052769.step2.split-tender.json`
  - **TC-052770** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052770.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052770.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052770.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052770.step3.purchase.json`
  - **TC-052771** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052771.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052771.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052771.step2.timeout-reversal.json`
  - **TC-052772** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052772.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052772.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052772.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052772.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052772.step4.timeout-reversal.json`
  - **TC-052773** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052773.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052773.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052773.step2.totals.json`
  - **TC-052775** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052775.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052776** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052776.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052777** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052777.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052788** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052788.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052726** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052726.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052727** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052727.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052728** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052728.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052729** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052729.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052730** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052730.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052732** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052732.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052733** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052733.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052737** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052737.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052738** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052738.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052739** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052739.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052740** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052740.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052740.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052740.step2.timeout-reversal.json`
  - **TC-052741** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052741.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052741.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052741.step2.timeout-reversal.json`
  - **TC-052742** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052742.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052742.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052742.step2.split-tender.json`
  - **TC-052743** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052743.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052743.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052743.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052743.step3.purchase.json`
  - **TC-052744** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052744.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052744.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052744.step2.timeout-reversal.json`
  - **TC-052745** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052745.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052745.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052745.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052745.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052745.step4.timeout-reversal.json`
  - **TC-052746** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052746.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052746.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052746.step2.totals.json`
  - **TC-052749** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052749.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052750** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052750.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052751** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052751.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052752** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052752.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052753** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052753.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052754** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052754.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052755** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052755.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052786** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052786.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052787** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052787.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052782** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052782.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052783** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052783.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052783.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052783.step2.totals.json`
  - **TC-052784** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052784.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052778** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052778.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052779** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052779.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052779.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052779.step2.totals.json`
  - **TC-052781** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052781.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052781.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052781.step2.void-return.json`
  - **TC-052785** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052785.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Global PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
