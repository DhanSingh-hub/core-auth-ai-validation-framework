# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-9b1bd0d58d` · Filter `pinless-cardtype-fix` · Selection `{"network": ["A_TODA_HORA_BANCO_POPULAR"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:01:30.150213+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:01:33.913794+00:00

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
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051941 |  | PASS | test_data/TD-TC-051941.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051943 |  | PASS | test_data/TD-TC-051943.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051944 |  | PASS | test_data/TD-TC-051944.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051945 |  | PASS | test_data/TD-TC-051945.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051947 |  | PASS | test_data/TD-TC-051947.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051948 |  | PASS | test_data/TD-TC-051948.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051952 |  | PASS | step 1: test_data/TD-TC-051952.step1.purchase.json; step 2: test_data/TD-TC-051952.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051953 |  | PASS | step 1: test_data/TD-TC-051953.step1.purchase.json; step 2: test_data/TD-TC-051953.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051954 |  | PASS | step 1: test_data/TD-TC-051954.step1.purchase.json; step 2: test_data/TD-TC-051954.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051955 |  | PASS | step 1: test_data/TD-TC-051955.step1.purchase.json; step 2: test_data/TD-TC-051955.step2.timeout-reversal.json; step 3: test_data/TD-TC-051955.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051956 |  | PASS | step 1: test_data/TD-TC-051956.step1.purchase.json; step 2: test_data/TD-TC-051956.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051957 |  | PASS | step 1: test_data/TD-TC-051957.step1.purchase.json; step 2: test_data/TD-TC-051957.step2.timeout-reversal.json; step 3: test_data/TD-TC-051957.step3.timeout-reversal.json; step 4: test_data/TD-TC-051957.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051958 |  | PASS | step 1: test_data/TD-TC-051958.step1.purchase.json; step 2: test_data/TD-TC-051958.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051960 |  | PASS | test_data/TD-TC-051960.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051961 |  | PASS | test_data/TD-TC-051961.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051962 |  | PASS | test_data/TD-TC-051962.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051973 |  | PASS | test_data/TD-TC-051973.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051911 |  | PASS | test_data/TD-TC-051911.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051912 |  | PASS | test_data/TD-TC-051912.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051913 |  | PASS | test_data/TD-TC-051913.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051914 |  | PASS | test_data/TD-TC-051914.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051915 |  | PASS | test_data/TD-TC-051915.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051917 |  | PASS | test_data/TD-TC-051917.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051918 |  | PASS | test_data/TD-TC-051918.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051922 |  | PASS | test_data/TD-TC-051922.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051923 |  | PASS | test_data/TD-TC-051923.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051924 |  | PASS | test_data/TD-TC-051924.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051925 |  | PASS | step 1: test_data/TD-TC-051925.step1.purchase.json; step 2: test_data/TD-TC-051925.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051926 |  | PASS | step 1: test_data/TD-TC-051926.step1.purchase.json; step 2: test_data/TD-TC-051926.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051927 |  | PASS | step 1: test_data/TD-TC-051927.step1.purchase.json; step 2: test_data/TD-TC-051927.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051928 |  | PASS | step 1: test_data/TD-TC-051928.step1.purchase.json; step 2: test_data/TD-TC-051928.step2.timeout-reversal.json; step 3: test_data/TD-TC-051928.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051929 |  | PASS | step 1: test_data/TD-TC-051929.step1.purchase.json; step 2: test_data/TD-TC-051929.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051930 |  | PASS | step 1: test_data/TD-TC-051930.step1.purchase.json; step 2: test_data/TD-TC-051930.step2.timeout-reversal.json; step 3: test_data/TD-TC-051930.step3.timeout-reversal.json; step 4: test_data/TD-TC-051930.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051931 |  | PASS | step 1: test_data/TD-TC-051931.step1.purchase.json; step 2: test_data/TD-TC-051931.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051934 |  | PASS | test_data/TD-TC-051934.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051935 |  | PASS | test_data/TD-TC-051935.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051936 |  | PASS | test_data/TD-TC-051936.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051937 |  | PASS | test_data/TD-TC-051937.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051938 |  | PASS | test_data/TD-TC-051938.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051939 |  | PASS | test_data/TD-TC-051939.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051940 |  | PASS | test_data/TD-TC-051940.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051971 |  | PASS | test_data/TD-TC-051971.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051972 |  | PASS | test_data/TD-TC-051972.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051967 |  | PASS | test_data/TD-TC-051967.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051968 |  | PASS | step 1: test_data/TD-TC-051968.step1.return.json; step 2: test_data/TD-TC-051968.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051969 |  | PASS | test_data/TD-TC-051969.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051963 |  | PASS | test_data/TD-TC-051963.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051964 |  | PASS | step 1: test_data/TD-TC-051964.step1.return.json; step 2: test_data/TD-TC-051964.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051966 |  | PASS | step 1: test_data/TD-TC-051966.step1.return.json; step 2: test_data/TD-TC-051966.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051970 |  | PASS | test_data/TD-TC-051970.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-735E5194 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-735E5194 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051941** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051941.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051943** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051943.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051944** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051944.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051945** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051945.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051947** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051947.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051948** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051948.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051952** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051952.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051952.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051952.step2.timeout-reversal.json`
  - **TC-051953** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051953.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051953.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051953.step2.timeout-reversal.json`
  - **TC-051954** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051954.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051954.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051954.step2.split-tender.json`
  - **TC-051955** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051955.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051955.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051955.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051955.step3.purchase.json`
  - **TC-051956** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051956.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051956.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051956.step2.timeout-reversal.json`
  - **TC-051957** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051957.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051957.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051957.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051957.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051957.step4.timeout-reversal.json`
  - **TC-051958** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051958.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051958.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051958.step2.totals.json`
  - **TC-051960** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051960.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051961** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051961.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051962** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051962.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051973** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051973.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051911** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051911.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051912** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051912.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051913** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051913.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051914** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051914.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051915** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051915.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051917** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051917.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051918** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051918.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051922** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051922.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051923** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051923.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051924** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051924.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051925** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051925.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051925.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051925.step2.timeout-reversal.json`
  - **TC-051926** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051926.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051926.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051926.step2.timeout-reversal.json`
  - **TC-051927** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051927.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051927.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051927.step2.split-tender.json`
  - **TC-051928** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051928.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051928.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051928.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051928.step3.purchase.json`
  - **TC-051929** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051929.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051929.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051929.step2.timeout-reversal.json`
  - **TC-051930** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051930.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051930.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051930.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051930.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051930.step4.timeout-reversal.json`
  - **TC-051931** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051931.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051931.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051931.step2.totals.json`
  - **TC-051934** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051934.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051935** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051935.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051936** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051936.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051937** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051937.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051938** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051938.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051939** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051939.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051940** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051940.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051971** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051971.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-051972** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051972.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051967** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051967.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051968** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051968.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051968.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051968.step2.totals.json`
  - **TC-051969** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051969.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051963** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051963.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051964** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051964.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051964.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051964.step2.totals.json`
  - **TC-051966** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051966.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051966.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-051966.step2.void-return.json`
  - **TC-051970** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051970.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
