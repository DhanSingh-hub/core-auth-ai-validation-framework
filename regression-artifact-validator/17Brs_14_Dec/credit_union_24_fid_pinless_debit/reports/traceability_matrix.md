# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-a67aebe784` · Filter `pinless-cardtype-fix` · Selection `{"network": ["CREDIT_UNION_24_FID"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:36:24.262684+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:36:33.807374+00:00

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
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052819 |  | PASS | test_data/TD-TC-052819.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052821 |  | PASS | test_data/TD-TC-052821.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052822 |  | PASS | test_data/TD-TC-052822.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052823 |  | PASS | test_data/TD-TC-052823.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052825 |  | PASS | test_data/TD-TC-052825.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052826 |  | PASS | test_data/TD-TC-052826.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052830 |  | PASS | step 1: test_data/TD-TC-052830.step1.purchase.json; step 2: test_data/TD-TC-052830.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052831 |  | PASS | step 1: test_data/TD-TC-052831.step1.purchase.json; step 2: test_data/TD-TC-052831.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052832 |  | PASS | step 1: test_data/TD-TC-052832.step1.purchase.json; step 2: test_data/TD-TC-052832.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052833 |  | PASS | step 1: test_data/TD-TC-052833.step1.purchase.json; step 2: test_data/TD-TC-052833.step2.timeout-reversal.json; step 3: test_data/TD-TC-052833.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052834 |  | PASS | step 1: test_data/TD-TC-052834.step1.purchase.json; step 2: test_data/TD-TC-052834.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052835 |  | PASS | step 1: test_data/TD-TC-052835.step1.purchase.json; step 2: test_data/TD-TC-052835.step2.timeout-reversal.json; step 3: test_data/TD-TC-052835.step3.timeout-reversal.json; step 4: test_data/TD-TC-052835.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052836 |  | PASS | step 1: test_data/TD-TC-052836.step1.purchase.json; step 2: test_data/TD-TC-052836.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052838 |  | PASS | test_data/TD-TC-052838.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052839 |  | PASS | test_data/TD-TC-052839.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052840 |  | PASS | test_data/TD-TC-052840.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052851 |  | PASS | test_data/TD-TC-052851.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052789 |  | PASS | test_data/TD-TC-052789.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052790 |  | PASS | test_data/TD-TC-052790.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052791 |  | PASS | test_data/TD-TC-052791.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052792 |  | PASS | test_data/TD-TC-052792.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052793 |  | PASS | test_data/TD-TC-052793.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052795 |  | PASS | test_data/TD-TC-052795.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052796 |  | PASS | test_data/TD-TC-052796.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052800 |  | PASS | test_data/TD-TC-052800.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052801 |  | PASS | test_data/TD-TC-052801.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052802 |  | PASS | test_data/TD-TC-052802.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052803 |  | PASS | step 1: test_data/TD-TC-052803.step1.purchase.json; step 2: test_data/TD-TC-052803.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052804 |  | PASS | step 1: test_data/TD-TC-052804.step1.purchase.json; step 2: test_data/TD-TC-052804.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052805 |  | PASS | step 1: test_data/TD-TC-052805.step1.purchase.json; step 2: test_data/TD-TC-052805.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052806 |  | PASS | step 1: test_data/TD-TC-052806.step1.purchase.json; step 2: test_data/TD-TC-052806.step2.timeout-reversal.json; step 3: test_data/TD-TC-052806.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052807 |  | PASS | step 1: test_data/TD-TC-052807.step1.purchase.json; step 2: test_data/TD-TC-052807.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052808 |  | PASS | step 1: test_data/TD-TC-052808.step1.purchase.json; step 2: test_data/TD-TC-052808.step2.timeout-reversal.json; step 3: test_data/TD-TC-052808.step3.timeout-reversal.json; step 4: test_data/TD-TC-052808.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052809 |  | PASS | step 1: test_data/TD-TC-052809.step1.purchase.json; step 2: test_data/TD-TC-052809.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052812 |  | PASS | test_data/TD-TC-052812.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052813 |  | PASS | test_data/TD-TC-052813.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052814 |  | PASS | test_data/TD-TC-052814.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052815 |  | PASS | test_data/TD-TC-052815.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052816 |  | PASS | test_data/TD-TC-052816.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052817 |  | PASS | test_data/TD-TC-052817.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052818 |  | PASS | test_data/TD-TC-052818.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052849 |  | PASS | test_data/TD-TC-052849.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052850 |  | PASS | test_data/TD-TC-052850.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052845 |  | PASS | test_data/TD-TC-052845.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052846 |  | PASS | step 1: test_data/TD-TC-052846.step1.return.json; step 2: test_data/TD-TC-052846.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052847 |  | PASS | test_data/TD-TC-052847.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-052841 |  | PASS | test_data/TD-TC-052841.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-052842 |  | PASS | step 1: test_data/TD-TC-052842.step1.return.json; step 2: test_data/TD-TC-052842.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-052844 |  | PASS | step 1: test_data/TD-TC-052844.step1.return.json; step 2: test_data/TD-TC-052844.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE | business_scenario | request | TC-052848 |  | PASS | test_data/TD-TC-052848.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-FEC625B1 | BUYPASS ATL105 Credit Union 24-FID PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-FEC625B1 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Credit Union 24-FID PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052819** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052819.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052821** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052821.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052822** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052822.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052823** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052823.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052825** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052825.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052826** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052826.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052830** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052830.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052830.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052830.step2.timeout-reversal.json`
  - **TC-052831** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052831.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052831.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052831.step2.timeout-reversal.json`
  - **TC-052832** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052832.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052832.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052832.step2.split-tender.json`
  - **TC-052833** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052833.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052833.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052833.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052833.step3.purchase.json`
  - **TC-052834** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052834.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052834.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052834.step2.timeout-reversal.json`
  - **TC-052835** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052835.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052835.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052835.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052835.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052835.step4.timeout-reversal.json`
  - **TC-052836** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052836.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052836.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052836.step2.totals.json`
  - **TC-052838** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052838.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052839** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052839.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052840** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052840.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052851** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052851.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052789** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052789.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052790** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052790.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052791** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052791.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052792** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052792.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052793** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052793.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052795** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052795.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052796** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052796.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052800** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052800.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052801** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052801.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052802** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052802.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052803** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052803.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052803.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052803.step2.timeout-reversal.json`
  - **TC-052804** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052804.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052804.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052804.step2.timeout-reversal.json`
  - **TC-052805** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052805.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052805.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052805.step2.split-tender.json`
  - **TC-052806** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052806.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052806.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052806.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052806.step3.purchase.json`
  - **TC-052807** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052807.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052807.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052807.step2.timeout-reversal.json`
  - **TC-052808** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052808.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052808.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052808.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052808.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052808.step4.timeout-reversal.json`
  - **TC-052809** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052809.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052809.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052809.step2.totals.json`
  - **TC-052812** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052812.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052813** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052813.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052814** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052814.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052815** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052815.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052816** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052816.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052817** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052817.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052818** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052818.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052849** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052849.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052850** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052850.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052845** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052845.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052846** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052846.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052846.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052846.step2.totals.json`
  - **TC-052847** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052847.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052841** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052841.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052842** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052842.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052842.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052842.step2.totals.json`
  - **TC-052844** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052844.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052844.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052844.step2.void-return.json`
  - **TC-052848** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052848.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CREDIT_UNION_24_FID-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Credit Union 24-FID PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
