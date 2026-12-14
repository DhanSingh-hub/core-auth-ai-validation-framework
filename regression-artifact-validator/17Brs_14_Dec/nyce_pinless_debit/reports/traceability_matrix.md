# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-f3eb2af5b9` · Filter `pinless-cardtype-fix` · Selection `{"network": ["NYCE"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T10:57:22.543538+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T10:57:25.167359+00:00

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
| Total scenarios / test cases | 75 / 123 |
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
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051842 |  | PASS | test_data/TD-TC-051842.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051844 |  | PASS | test_data/TD-TC-051844.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051845 |  | PASS | test_data/TD-TC-051845.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051846 |  | PASS | test_data/TD-TC-051846.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051848 |  | PASS | test_data/TD-TC-051848.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051849 |  | PASS | test_data/TD-TC-051849.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051853 |  | PASS | step 1: test_data/TD-TC-051853.step1.purchase.json; step 2: test_data/TD-TC-051853.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051854 |  | PASS | step 1: test_data/TD-TC-051854.step1.purchase.json; step 2: test_data/TD-TC-051854.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051855 |  | PASS | step 1: test_data/TD-TC-051855.step1.purchase.json; step 2: test_data/TD-TC-051855.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051856 |  | PASS | step 1: test_data/TD-TC-051856.step1.purchase.json; step 2: test_data/TD-TC-051856.step2.timeout-reversal.json; step 3: test_data/TD-TC-051856.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051857 |  | PASS | step 1: test_data/TD-TC-051857.step1.purchase.json; step 2: test_data/TD-TC-051857.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051858 |  | PASS | step 1: test_data/TD-TC-051858.step1.purchase.json; step 2: test_data/TD-TC-051858.step2.timeout-reversal.json; step 3: test_data/TD-TC-051858.step3.timeout-reversal.json; step 4: test_data/TD-TC-051858.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051859 |  | PASS | step 1: test_data/TD-TC-051859.step1.purchase.json; step 2: test_data/TD-TC-051859.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051861 |  | PASS | test_data/TD-TC-051861.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051862 |  | PASS | test_data/TD-TC-051862.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051863 |  | PASS | test_data/TD-TC-051863.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051762 |  | PASS | test_data/TD-TC-051762.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051763 |  | PASS | test_data/TD-TC-051763.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051764 |  | PASS | test_data/TD-TC-051764.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051765 |  | PASS | test_data/TD-TC-051765.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051766 |  | PASS | test_data/TD-TC-051766.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051767 |  | PASS | test_data/TD-TC-051767.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051768 |  | PASS | test_data/TD-TC-051768.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051769 |  | PASS | test_data/TD-TC-051769.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051770 |  | PASS | test_data/TD-TC-051770.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051771 |  | PASS | test_data/TD-TC-051771.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051772 |  | PASS | test_data/TD-TC-051772.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051773 |  | PASS | test_data/TD-TC-051773.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051774 |  | PASS | test_data/TD-TC-051774.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051775 |  | PASS | step 1: test_data/TD-TC-051775.step1.purchase.json; step 2: test_data/TD-TC-051775.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051776 |  | PASS | step 1: test_data/TD-TC-051776.step1.purchase.json; step 2: test_data/TD-TC-051776.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051777 |  | PASS | step 1: test_data/TD-TC-051777.step1.purchase.json; step 2: test_data/TD-TC-051777.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051778 |  | PASS | step 1: test_data/TD-TC-051778.step1.purchase.json; step 2: test_data/TD-TC-051778.step2.timeout-reversal.json; step 3: test_data/TD-TC-051778.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051779 |  | PASS | step 1: test_data/TD-TC-051779.step1.purchase.json; step 2: test_data/TD-TC-051779.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051780 |  | PASS | step 1: test_data/TD-TC-051780.step1.purchase.json; step 2: test_data/TD-TC-051780.step2.timeout-reversal.json; step 3: test_data/TD-TC-051780.step3.timeout-reversal.json; step 4: test_data/TD-TC-051780.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051781 |  | PASS | step 1: test_data/TD-TC-051781.step1.purchase.json; step 2: test_data/TD-TC-051781.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051782 |  | PASS | test_data/TD-TC-051782.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051784 |  | PASS | test_data/TD-TC-051784.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051785 |  | PASS | test_data/TD-TC-051785.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051786 |  | PASS | test_data/TD-TC-051786.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051906 |  | PASS | test_data/TD-TC-051906.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051908 |  | PASS | test_data/TD-TC-051908.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051909 |  | PASS | test_data/TD-TC-051909.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051787 |  | PASS | test_data/TD-TC-051787.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051788 |  | PASS | test_data/TD-TC-051788.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051789 |  | PASS | test_data/TD-TC-051789.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051790 |  | PASS | test_data/TD-TC-051790.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051791 |  | PASS | test_data/TD-TC-051791.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051792 |  | PASS | test_data/TD-TC-051792.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051793 |  | PASS | test_data/TD-TC-051793.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051794 |  | PASS | test_data/TD-TC-051794.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051795 |  | PASS | test_data/TD-TC-051795.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051796 |  | PASS | test_data/TD-TC-051796.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051797 |  | PASS | test_data/TD-TC-051797.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051798 |  | PASS | test_data/TD-TC-051798.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051799 |  | PASS | step 1: test_data/TD-TC-051799.step1.purchase.json; step 2: test_data/TD-TC-051799.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051800 |  | PASS | step 1: test_data/TD-TC-051800.step1.purchase.json; step 2: test_data/TD-TC-051800.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051801 |  | PASS | step 1: test_data/TD-TC-051801.step1.purchase.json; step 2: test_data/TD-TC-051801.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051802 |  | PASS | step 1: test_data/TD-TC-051802.step1.purchase.json; step 2: test_data/TD-TC-051802.step2.timeout-reversal.json; step 3: test_data/TD-TC-051802.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051803 |  | PASS | step 1: test_data/TD-TC-051803.step1.purchase.json; step 2: test_data/TD-TC-051803.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051804 |  | PASS | step 1: test_data/TD-TC-051804.step1.purchase.json; step 2: test_data/TD-TC-051804.step2.timeout-reversal.json; step 3: test_data/TD-TC-051804.step3.timeout-reversal.json; step 4: test_data/TD-TC-051804.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051805 |  | PASS | step 1: test_data/TD-TC-051805.step1.purchase.json; step 2: test_data/TD-TC-051805.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051806 |  | PASS | test_data/TD-TC-051806.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051808 |  | PASS | test_data/TD-TC-051808.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051809 |  | PASS | test_data/TD-TC-051809.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051810 |  | PASS | test_data/TD-TC-051810.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051905 |  | PASS | test_data/TD-TC-051905.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051910 |  | PASS | test_data/TD-TC-051910.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051865 |  | PASS | test_data/TD-TC-051865.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051867 |  | PASS | test_data/TD-TC-051867.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051868 |  | PASS | test_data/TD-TC-051868.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051869 |  | PASS | test_data/TD-TC-051869.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051871 |  | PASS | test_data/TD-TC-051871.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051872 |  | PASS | test_data/TD-TC-051872.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051876 |  | PASS | step 1: test_data/TD-TC-051876.step1.purchase.json; step 2: test_data/TD-TC-051876.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051877 |  | PASS | step 1: test_data/TD-TC-051877.step1.purchase.json; step 2: test_data/TD-TC-051877.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051878 |  | PASS | step 1: test_data/TD-TC-051878.step1.purchase.json; step 2: test_data/TD-TC-051878.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051879 |  | PASS | step 1: test_data/TD-TC-051879.step1.purchase.json; step 2: test_data/TD-TC-051879.step2.timeout-reversal.json; step 3: test_data/TD-TC-051879.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051880 |  | PASS | step 1: test_data/TD-TC-051880.step1.purchase.json; step 2: test_data/TD-TC-051880.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051881 |  | PASS | step 1: test_data/TD-TC-051881.step1.purchase.json; step 2: test_data/TD-TC-051881.step2.timeout-reversal.json; step 3: test_data/TD-TC-051881.step3.timeout-reversal.json; step 4: test_data/TD-TC-051881.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051882 |  | PASS | step 1: test_data/TD-TC-051882.step1.purchase.json; step 2: test_data/TD-TC-051882.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051884 |  | PASS | test_data/TD-TC-051884.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051885 |  | PASS | test_data/TD-TC-051885.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051886 |  | PASS | test_data/TD-TC-051886.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051811 |  | PASS | test_data/TD-TC-051811.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051812 |  | PASS | test_data/TD-TC-051812.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051813 |  | PASS | test_data/TD-TC-051813.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051814 |  | PASS | test_data/TD-TC-051814.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051815 |  | PASS | test_data/TD-TC-051815.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051817 |  | PASS | test_data/TD-TC-051817.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051818 |  | PASS | test_data/TD-TC-051818.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051822 |  | PASS | test_data/TD-TC-051822.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051823 |  | PASS | test_data/TD-TC-051823.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051824 |  | PASS | test_data/TD-TC-051824.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051825 |  | PASS | step 1: test_data/TD-TC-051825.step1.purchase.json; step 2: test_data/TD-TC-051825.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051826 |  | PASS | step 1: test_data/TD-TC-051826.step1.purchase.json; step 2: test_data/TD-TC-051826.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051827 |  | PASS | step 1: test_data/TD-TC-051827.step1.purchase.json; step 2: test_data/TD-TC-051827.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051828 |  | PASS | step 1: test_data/TD-TC-051828.step1.purchase.json; step 2: test_data/TD-TC-051828.step2.timeout-reversal.json; step 3: test_data/TD-TC-051828.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051829 |  | PASS | step 1: test_data/TD-TC-051829.step1.purchase.json; step 2: test_data/TD-TC-051829.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051830 |  | PASS | step 1: test_data/TD-TC-051830.step1.purchase.json; step 2: test_data/TD-TC-051830.step2.timeout-reversal.json; step 3: test_data/TD-TC-051830.step3.timeout-reversal.json; step 4: test_data/TD-TC-051830.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051831 |  | PASS | step 1: test_data/TD-TC-051831.step1.purchase.json; step 2: test_data/TD-TC-051831.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051834 |  | PASS | test_data/TD-TC-051834.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051835 |  | PASS | test_data/TD-TC-051835.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051837 |  | PASS | test_data/TD-TC-051837.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051838 |  | PASS | test_data/TD-TC-051838.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051839 |  | PASS | test_data/TD-TC-051839.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051840 |  | PASS | test_data/TD-TC-051840.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051841 |  | PASS | test_data/TD-TC-051841.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051898 |  | PASS | test_data/TD-TC-051898.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051899 |  | PASS | step 1: test_data/TD-TC-051899.step1.return.json; step 2: test_data/TD-TC-051899.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051900 |  | PASS | test_data/TD-TC-051900.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-051888 |  | PASS | test_data/TD-TC-051888.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT | business_scenario | request | TC-051889 |  | PASS | step 1: test_data/TD-TC-051889.step1.return.json; step 2: test_data/TD-TC-051889.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051891 |  | PASS | test_data/TD-TC-051891.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051892 |  | PASS | step 1: test_data/TD-TC-051892.step1.return.json; step 2: test_data/TD-TC-051892.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051904 |  | PASS | test_data/TD-TC-051904.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051907 |  | PASS | test_data/TD-TC-051907.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-051901 |  | PASS | test_data/TD-TC-051901.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-051902 |  | PASS | step 1: test_data/TD-TC-051902.step1.return.json; step 2: test_data/TD-TC-051902.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK | business_scenario | request | TC-051903 |  | PASS | test_data/TD-TC-051903.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-051894 |  | PASS | test_data/TD-TC-051894.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-051895 |  | PASS | step 1: test_data/TD-TC-051895.step1.return.json; step 2: test_data/TD-TC-051895.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE | business_scenario | request | TC-051897 |  | PASS | step 1: test_data/TD-TC-051897.step1.return.json; step 2: test_data/TD-TC-051897.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-D94CD207 | BUYPASS ATL105 NYCE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-D94CD207 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 NYCE PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051842** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051842.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051844** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051844.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051845** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051845.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051846** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051846.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051848** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051848.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051849** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051849.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051853** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051853.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051853.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051853.step2.timeout-reversal.json`
  - **TC-051854** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051854.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051854.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051854.step2.timeout-reversal.json`
  - **TC-051855** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051855.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051855.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051855.step2.split-tender.json`
  - **TC-051856** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051856.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051856.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051856.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051856.step3.purchase.json`
  - **TC-051857** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051857.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051857.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051857.step2.timeout-reversal.json`
  - **TC-051858** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051858.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051858.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051858.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051858.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051858.step4.timeout-reversal.json`
  - **TC-051859** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051859.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051859.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051859.step2.totals.json`
  - **TC-051861** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051861.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051862** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051862.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051863** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051863.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051762** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051762.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051763** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051763.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051764** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051764.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051765** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051765.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051766** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051766.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051767** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051767.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051768** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051768.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051769** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051769.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051770** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051770.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051771** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051771.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051772** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051772.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051773** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051773.json` — 4 segments, 37 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051774** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051774.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051775** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051775.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051775.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051775.step2.timeout-reversal.json`
  - **TC-051776** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051776.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051776.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051776.step2.timeout-reversal.json`
  - **TC-051777** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051777.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051777.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051777.step2.split-tender.json`
  - **TC-051778** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051778.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051778.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051778.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051778.step3.purchase.json`
  - **TC-051779** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051779.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051779.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051779.step2.timeout-reversal.json`
  - **TC-051780** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051780.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051780.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051780.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051780.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051780.step4.timeout-reversal.json`
  - **TC-051781** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051781.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051781.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051781.step2.totals.json`
  - **TC-051782** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051782.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051784** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051784.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051785** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051785.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051786** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051786.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051906** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051906.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
  - **TC-051908** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051908.json` — 3 segments, 26 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051909** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051909.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051787** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051787.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051788** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051788.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051789** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051789.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051790** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051790.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051791** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051791.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051792** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051792.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051793** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051793.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051794** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051794.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051795** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051795.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051796** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051796.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051797** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051797.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051798** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051798.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051799** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051799.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051799.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051799.step2.timeout-reversal.json`
  - **TC-051800** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051800.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051800.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051800.step2.timeout-reversal.json`
  - **TC-051801** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051801.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051801.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051801.step2.split-tender.json`
  - **TC-051802** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051802.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051802.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051802.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051802.step3.purchase.json`
  - **TC-051803** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051803.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051803.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051803.step2.timeout-reversal.json`
  - **TC-051804** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051804.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051804.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051804.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051804.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051804.step4.timeout-reversal.json`
  - **TC-051805** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051805.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051805.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051805.step2.totals.json`
  - **TC-051806** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051806.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051808** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051808.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051809** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051809.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051810** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051810.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051905** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051905.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-051910** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051910.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 06152514307` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051865** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051865.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051867** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051867.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051868** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051868.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051869** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051869.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051871** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051871.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051872** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051872.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051876** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051876.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051876.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051876.step2.timeout-reversal.json`
  - **TC-051877** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051877.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051877.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051877.step2.timeout-reversal.json`
  - **TC-051878** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051878.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051878.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051878.step2.split-tender.json`
  - **TC-051879** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051879.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051879.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051879.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051879.step3.purchase.json`
  - **TC-051880** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051880.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051880.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051880.step2.timeout-reversal.json`
  - **TC-051881** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051881.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051881.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051881.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051881.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051881.step4.timeout-reversal.json`
  - **TC-051882** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051882.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051882.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051882.step2.totals.json`
  - **TC-051884** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051884.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051885** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051885.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051886** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051886.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051811** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051811.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051812** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051812.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051813** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051813.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051814** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051814.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051815** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051815.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051817** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051817.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051818** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051818.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051822** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051822.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051823** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051823.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051824** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051824.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051825** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051825.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051825.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051825.step2.timeout-reversal.json`
  - **TC-051826** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051826.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051826.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051826.step2.timeout-reversal.json`
  - **TC-051827** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051827.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051827.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051827.step2.split-tender.json`
  - **TC-051828** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051828.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051828.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051828.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051828.step3.purchase.json`
  - **TC-051829** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051829.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051829.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051829.step2.timeout-reversal.json`
  - **TC-051830** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051830.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051830.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051830.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051830.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051830.step4.timeout-reversal.json`
  - **TC-051831** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051831.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051831.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051831.step2.totals.json`
  - **TC-051834** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051834.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051835** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051835.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051837** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051837.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051838** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051838.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051839** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051839.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051840** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051840.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051841** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051841.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051898** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051898.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051899** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051899.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051899.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051899.step2.totals.json`
  - **TC-051900** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051900.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051888** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051888.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051889** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051889.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051889.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051889.step2.totals.json`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051891** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051891.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051892** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051892.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051892.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051892.step2.totals.json`
  - **TC-051904** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051904.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
  - **TC-051907** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051907.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051901** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback — TC-051901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051901.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051902** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback — TC-051902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051902.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051902.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051902.step2.totals.json`
  - **TC-051903** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback — TC-051903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051903.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051894** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051894.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051895** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051895.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051895.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051895.step2.totals.json`
  - **TC-051897** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051897.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051897.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-051897.step2.void-return.json`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-NYCE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 NYCE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
