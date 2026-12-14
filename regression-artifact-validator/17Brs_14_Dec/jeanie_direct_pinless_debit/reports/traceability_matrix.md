# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-3b36ad08fe` · Filter `pinless-cardtype-fix` · Selection `{"network": ["JEANIE_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:42:41.026824+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:42:42.909870+00:00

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
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052945 |  | PASS | test_data/TD-TC-052945.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052947 |  | PASS | test_data/TD-TC-052947.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052948 |  | PASS | test_data/TD-TC-052948.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052949 |  | PASS | test_data/TD-TC-052949.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052951 |  | PASS | test_data/TD-TC-052951.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052952 |  | PASS | test_data/TD-TC-052952.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052956 |  | PASS | step 1: test_data/TD-TC-052956.step1.purchase.json; step 2: test_data/TD-TC-052956.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052957 |  | PASS | step 1: test_data/TD-TC-052957.step1.purchase.json; step 2: test_data/TD-TC-052957.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052958 |  | PASS | step 1: test_data/TD-TC-052958.step1.purchase.json; step 2: test_data/TD-TC-052958.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052959 |  | PASS | step 1: test_data/TD-TC-052959.step1.purchase.json; step 2: test_data/TD-TC-052959.step2.timeout-reversal.json; step 3: test_data/TD-TC-052959.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052960 |  | PASS | step 1: test_data/TD-TC-052960.step1.purchase.json; step 2: test_data/TD-TC-052960.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052961 |  | PASS | step 1: test_data/TD-TC-052961.step1.purchase.json; step 2: test_data/TD-TC-052961.step2.timeout-reversal.json; step 3: test_data/TD-TC-052961.step3.timeout-reversal.json; step 4: test_data/TD-TC-052961.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052962 |  | PASS | step 1: test_data/TD-TC-052962.step1.purchase.json; step 2: test_data/TD-TC-052962.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052964 |  | PASS | test_data/TD-TC-052964.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052965 |  | PASS | test_data/TD-TC-052965.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052966 |  | PASS | test_data/TD-TC-052966.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052977 |  | PASS | test_data/TD-TC-052977.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052915 |  | PASS | test_data/TD-TC-052915.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052916 |  | PASS | test_data/TD-TC-052916.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052917 |  | PASS | test_data/TD-TC-052917.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052918 |  | PASS | test_data/TD-TC-052918.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052919 |  | PASS | test_data/TD-TC-052919.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052921 |  | PASS | test_data/TD-TC-052921.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052922 |  | PASS | test_data/TD-TC-052922.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052926 |  | PASS | test_data/TD-TC-052926.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052927 |  | PASS | test_data/TD-TC-052927.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052928 |  | PASS | test_data/TD-TC-052928.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052929 |  | PASS | step 1: test_data/TD-TC-052929.step1.purchase.json; step 2: test_data/TD-TC-052929.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052930 |  | PASS | step 1: test_data/TD-TC-052930.step1.purchase.json; step 2: test_data/TD-TC-052930.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052931 |  | PASS | step 1: test_data/TD-TC-052931.step1.purchase.json; step 2: test_data/TD-TC-052931.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052932 |  | PASS | step 1: test_data/TD-TC-052932.step1.purchase.json; step 2: test_data/TD-TC-052932.step2.timeout-reversal.json; step 3: test_data/TD-TC-052932.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052933 |  | PASS | step 1: test_data/TD-TC-052933.step1.purchase.json; step 2: test_data/TD-TC-052933.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052934 |  | PASS | step 1: test_data/TD-TC-052934.step1.purchase.json; step 2: test_data/TD-TC-052934.step2.timeout-reversal.json; step 3: test_data/TD-TC-052934.step3.timeout-reversal.json; step 4: test_data/TD-TC-052934.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052935 |  | PASS | step 1: test_data/TD-TC-052935.step1.purchase.json; step 2: test_data/TD-TC-052935.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052938 |  | PASS | test_data/TD-TC-052938.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052939 |  | PASS | test_data/TD-TC-052939.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052940 |  | PASS | test_data/TD-TC-052940.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052941 |  | PASS | test_data/TD-TC-052941.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052942 |  | PASS | test_data/TD-TC-052942.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052943 |  | PASS | test_data/TD-TC-052943.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052944 |  | PASS | test_data/TD-TC-052944.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052975 |  | PASS | test_data/TD-TC-052975.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052976 |  | PASS | test_data/TD-TC-052976.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052971 |  | PASS | test_data/TD-TC-052971.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052972 |  | PASS | step 1: test_data/TD-TC-052972.step1.return.json; step 2: test_data/TD-TC-052972.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052973 |  | PASS | test_data/TD-TC-052973.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052967 |  | PASS | test_data/TD-TC-052967.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052968 |  | PASS | step 1: test_data/TD-TC-052968.step1.return.json; step 2: test_data/TD-TC-052968.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052970 |  | PASS | step 1: test_data/TD-TC-052970.step1.return.json; step 2: test_data/TD-TC-052970.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052974 |  | PASS | test_data/TD-TC-052974.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-01485B72 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Jeanie Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052945** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052945.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052947** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052947.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052948** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052948.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052949** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052949.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052951** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052951.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052952** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052952.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052956** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052956.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052956.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052956.step2.timeout-reversal.json`
  - **TC-052957** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052957.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052957.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052957.step2.timeout-reversal.json`
  - **TC-052958** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052958.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052958.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052958.step2.split-tender.json`
  - **TC-052959** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052959.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052959.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052959.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052959.step3.purchase.json`
  - **TC-052960** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052960.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052960.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052960.step2.timeout-reversal.json`
  - **TC-052961** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052961.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052961.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052961.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052961.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052961.step4.timeout-reversal.json`
  - **TC-052962** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052962.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052962.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052962.step2.totals.json`
  - **TC-052964** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052964.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052965** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052965.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052966** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052966.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052977** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052977.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052915** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052915.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052916** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052916.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052917** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052917.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052918** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052918.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052919** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052919.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052921** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052921.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052922** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052922.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052926** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052926.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052927** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052927.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052928** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052928.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052929** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052929.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052929.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052929.step2.timeout-reversal.json`
  - **TC-052930** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052930.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052930.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052930.step2.timeout-reversal.json`
  - **TC-052931** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052931.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052931.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052931.step2.split-tender.json`
  - **TC-052932** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052932.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052932.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052932.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052932.step3.purchase.json`
  - **TC-052933** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052933.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052933.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052933.step2.timeout-reversal.json`
  - **TC-052934** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052934.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052934.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052934.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052934.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052934.step4.timeout-reversal.json`
  - **TC-052935** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052935.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052935.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052935.step2.totals.json`
  - **TC-052938** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052938.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052939** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052939.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052940** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052940.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052941** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052941.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052942** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052942.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052943** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052943.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052944** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052944.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052975** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052975.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052976** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052976.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052971** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052971.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052972** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052972.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052972.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052972.step2.totals.json`
  - **TC-052973** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052973.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052967** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052967.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052968** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052968.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052968.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052968.step2.totals.json`
  - **TC-052970** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052970.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052970.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052970.step2.void-return.json`
  - **TC-052974** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052974.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
