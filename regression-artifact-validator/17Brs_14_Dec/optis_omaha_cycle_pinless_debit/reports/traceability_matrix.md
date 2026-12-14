# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-a7036f9a2b` · Filter `pinless-cardtype-fix` · Selection `{"network": ["OPTIS_OMAHA_CYCLE"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:40:23.135755+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:40:25.573123+00:00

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
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052882 |  | PASS | test_data/TD-TC-052882.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052884 |  | PASS | test_data/TD-TC-052884.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052885 |  | PASS | test_data/TD-TC-052885.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052886 |  | PASS | test_data/TD-TC-052886.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052888 |  | PASS | test_data/TD-TC-052888.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052889 |  | PASS | test_data/TD-TC-052889.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052893 |  | PASS | step 1: test_data/TD-TC-052893.step1.purchase.json; step 2: test_data/TD-TC-052893.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052894 |  | PASS | step 1: test_data/TD-TC-052894.step1.purchase.json; step 2: test_data/TD-TC-052894.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052895 |  | PASS | step 1: test_data/TD-TC-052895.step1.purchase.json; step 2: test_data/TD-TC-052895.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052896 |  | PASS | step 1: test_data/TD-TC-052896.step1.purchase.json; step 2: test_data/TD-TC-052896.step2.timeout-reversal.json; step 3: test_data/TD-TC-052896.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052897 |  | PASS | step 1: test_data/TD-TC-052897.step1.purchase.json; step 2: test_data/TD-TC-052897.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052898 |  | PASS | step 1: test_data/TD-TC-052898.step1.purchase.json; step 2: test_data/TD-TC-052898.step2.timeout-reversal.json; step 3: test_data/TD-TC-052898.step3.timeout-reversal.json; step 4: test_data/TD-TC-052898.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052899 |  | PASS | step 1: test_data/TD-TC-052899.step1.purchase.json; step 2: test_data/TD-TC-052899.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052901 |  | PASS | test_data/TD-TC-052901.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052902 |  | PASS | test_data/TD-TC-052902.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052903 |  | PASS | test_data/TD-TC-052903.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052914 |  | PASS | test_data/TD-TC-052914.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052852 |  | PASS | test_data/TD-TC-052852.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052853 |  | PASS | test_data/TD-TC-052853.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052854 |  | PASS | test_data/TD-TC-052854.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052855 |  | PASS | test_data/TD-TC-052855.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052856 |  | PASS | test_data/TD-TC-052856.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052858 |  | PASS | test_data/TD-TC-052858.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052859 |  | PASS | test_data/TD-TC-052859.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052863 |  | PASS | test_data/TD-TC-052863.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052864 |  | PASS | test_data/TD-TC-052864.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052865 |  | PASS | test_data/TD-TC-052865.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052866 |  | PASS | step 1: test_data/TD-TC-052866.step1.purchase.json; step 2: test_data/TD-TC-052866.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052867 |  | PASS | step 1: test_data/TD-TC-052867.step1.purchase.json; step 2: test_data/TD-TC-052867.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052868 |  | PASS | step 1: test_data/TD-TC-052868.step1.purchase.json; step 2: test_data/TD-TC-052868.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052869 |  | PASS | step 1: test_data/TD-TC-052869.step1.purchase.json; step 2: test_data/TD-TC-052869.step2.timeout-reversal.json; step 3: test_data/TD-TC-052869.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052870 |  | PASS | step 1: test_data/TD-TC-052870.step1.purchase.json; step 2: test_data/TD-TC-052870.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052871 |  | PASS | step 1: test_data/TD-TC-052871.step1.purchase.json; step 2: test_data/TD-TC-052871.step2.timeout-reversal.json; step 3: test_data/TD-TC-052871.step3.timeout-reversal.json; step 4: test_data/TD-TC-052871.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052872 |  | PASS | step 1: test_data/TD-TC-052872.step1.purchase.json; step 2: test_data/TD-TC-052872.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052875 |  | PASS | test_data/TD-TC-052875.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052876 |  | PASS | test_data/TD-TC-052876.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052877 |  | PASS | test_data/TD-TC-052877.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052878 |  | PASS | test_data/TD-TC-052878.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052879 |  | PASS | test_data/TD-TC-052879.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052880 |  | PASS | test_data/TD-TC-052880.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052881 |  | PASS | test_data/TD-TC-052881.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052912 |  | PASS | test_data/TD-TC-052912.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052913 |  | PASS | test_data/TD-TC-052913.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052908 |  | PASS | test_data/TD-TC-052908.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052909 |  | PASS | step 1: test_data/TD-TC-052909.step1.return.json; step 2: test_data/TD-TC-052909.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052910 |  | PASS | test_data/TD-TC-052910.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-052904 |  | PASS | test_data/TD-TC-052904.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-052905 |  | PASS | step 1: test_data/TD-TC-052905.step1.return.json; step 2: test_data/TD-TC-052905.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-052907 |  | PASS | step 1: test_data/TD-TC-052907.step1.return.json; step 2: test_data/TD-TC-052907.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-052911 |  | PASS | test_data/TD-TC-052911.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-8D19C54B — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052882** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052882.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052884** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052884.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052885** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052885.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052886** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052886.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052888** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052888.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052889** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052889.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052893** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052893.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052893.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052893.step2.timeout-reversal.json`
  - **TC-052894** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052894.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052894.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052894.step2.timeout-reversal.json`
  - **TC-052895** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052895.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052895.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052895.step2.split-tender.json`
  - **TC-052896** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052896.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052896.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052896.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052896.step3.purchase.json`
  - **TC-052897** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052897.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052897.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052897.step2.timeout-reversal.json`
  - **TC-052898** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052898.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052898.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052898.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052898.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052898.step4.timeout-reversal.json`
  - **TC-052899** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052899.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052899.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052899.step2.totals.json`
  - **TC-052901** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052901.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052902** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052902.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052903** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052903.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052914** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052914.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052852** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052852.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052853** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052853.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052854** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052854.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052855** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052855.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052856** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052856.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052858** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052858.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052859** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052859.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052863** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052863.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052864** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052864.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052865** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052865.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052866** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052866.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052866.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052866.step2.timeout-reversal.json`
  - **TC-052867** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052867.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052867.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052867.step2.timeout-reversal.json`
  - **TC-052868** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052868.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052868.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052868.step2.split-tender.json`
  - **TC-052869** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052869.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052869.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052869.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052869.step3.purchase.json`
  - **TC-052870** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052870.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052870.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052870.step2.timeout-reversal.json`
  - **TC-052871** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052871.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052871.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052871.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052871.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052871.step4.timeout-reversal.json`
  - **TC-052872** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052872.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052872.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052872.step2.totals.json`
  - **TC-052875** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052875.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052876** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052876.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052877** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052877.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052878** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052878.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052879** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052879.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052880** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052880.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052881** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052881.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052912** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052912.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052913** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052913.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052908** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052908.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052909** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052909.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052909.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052909.step2.totals.json`
  - **TC-052910** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052910.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052904** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052904.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052905** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052905.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052905.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052905.step2.totals.json`
  - **TC-052907** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052907.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052907.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052907.step2.void-return.json`
  - **TC-052911** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052911.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
