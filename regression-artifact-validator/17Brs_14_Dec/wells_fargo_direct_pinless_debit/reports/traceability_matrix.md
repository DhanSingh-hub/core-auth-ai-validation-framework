# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-28702e1980` · Filter `pinless-cardtype-fix` · Selection `{"network": ["WELLS_FARGO_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:19:55.862590+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:19:58.357722+00:00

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
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052405 |  | PASS | test_data/TD-TC-052405.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052407 |  | PASS | test_data/TD-TC-052407.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052408 |  | PASS | test_data/TD-TC-052408.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052409 |  | PASS | test_data/TD-TC-052409.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052411 |  | PASS | test_data/TD-TC-052411.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052412 |  | PASS | test_data/TD-TC-052412.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052416 |  | PASS | step 1: test_data/TD-TC-052416.step1.purchase.json; step 2: test_data/TD-TC-052416.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052417 |  | PASS | step 1: test_data/TD-TC-052417.step1.purchase.json; step 2: test_data/TD-TC-052417.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052418 |  | PASS | step 1: test_data/TD-TC-052418.step1.purchase.json; step 2: test_data/TD-TC-052418.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052419 |  | PASS | step 1: test_data/TD-TC-052419.step1.purchase.json; step 2: test_data/TD-TC-052419.step2.timeout-reversal.json; step 3: test_data/TD-TC-052419.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052420 |  | PASS | step 1: test_data/TD-TC-052420.step1.purchase.json; step 2: test_data/TD-TC-052420.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052421 |  | PASS | step 1: test_data/TD-TC-052421.step1.purchase.json; step 2: test_data/TD-TC-052421.step2.timeout-reversal.json; step 3: test_data/TD-TC-052421.step3.timeout-reversal.json; step 4: test_data/TD-TC-052421.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052422 |  | PASS | step 1: test_data/TD-TC-052422.step1.purchase.json; step 2: test_data/TD-TC-052422.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052424 |  | PASS | test_data/TD-TC-052424.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052425 |  | PASS | test_data/TD-TC-052425.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052426 |  | PASS | test_data/TD-TC-052426.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052437 |  | PASS | test_data/TD-TC-052437.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052375 |  | PASS | test_data/TD-TC-052375.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052376 |  | PASS | test_data/TD-TC-052376.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052377 |  | PASS | test_data/TD-TC-052377.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052378 |  | PASS | test_data/TD-TC-052378.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052379 |  | PASS | test_data/TD-TC-052379.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052381 |  | PASS | test_data/TD-TC-052381.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052382 |  | PASS | test_data/TD-TC-052382.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052386 |  | PASS | test_data/TD-TC-052386.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052387 |  | PASS | test_data/TD-TC-052387.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052388 |  | PASS | test_data/TD-TC-052388.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052389 |  | PASS | step 1: test_data/TD-TC-052389.step1.purchase.json; step 2: test_data/TD-TC-052389.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052390 |  | PASS | step 1: test_data/TD-TC-052390.step1.purchase.json; step 2: test_data/TD-TC-052390.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052391 |  | PASS | step 1: test_data/TD-TC-052391.step1.purchase.json; step 2: test_data/TD-TC-052391.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052392 |  | PASS | step 1: test_data/TD-TC-052392.step1.purchase.json; step 2: test_data/TD-TC-052392.step2.timeout-reversal.json; step 3: test_data/TD-TC-052392.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052393 |  | PASS | step 1: test_data/TD-TC-052393.step1.purchase.json; step 2: test_data/TD-TC-052393.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052394 |  | PASS | step 1: test_data/TD-TC-052394.step1.purchase.json; step 2: test_data/TD-TC-052394.step2.timeout-reversal.json; step 3: test_data/TD-TC-052394.step3.timeout-reversal.json; step 4: test_data/TD-TC-052394.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052395 |  | PASS | step 1: test_data/TD-TC-052395.step1.purchase.json; step 2: test_data/TD-TC-052395.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052398 |  | PASS | test_data/TD-TC-052398.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052399 |  | PASS | test_data/TD-TC-052399.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052400 |  | PASS | test_data/TD-TC-052400.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052401 |  | PASS | test_data/TD-TC-052401.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052402 |  | PASS | test_data/TD-TC-052402.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052403 |  | PASS | test_data/TD-TC-052403.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052404 |  | PASS | test_data/TD-TC-052404.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052435 |  | PASS | test_data/TD-TC-052435.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052436 |  | PASS | test_data/TD-TC-052436.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052431 |  | PASS | test_data/TD-TC-052431.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052432 |  | PASS | step 1: test_data/TD-TC-052432.step1.return.json; step 2: test_data/TD-TC-052432.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052433 |  | PASS | test_data/TD-TC-052433.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052427 |  | PASS | test_data/TD-TC-052427.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052428 |  | PASS | step 1: test_data/TD-TC-052428.step1.return.json; step 2: test_data/TD-TC-052428.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052430 |  | PASS | step 1: test_data/TD-TC-052430.step1.return.json; step 2: test_data/TD-TC-052430.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052434 |  | PASS | test_data/TD-TC-052434.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-88556253 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Wells Fargo Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052405** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052405.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052407** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052407.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052408** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052408.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052409** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052409.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052411** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052411.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052412** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052412.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052416** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052416.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052416.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052416.step2.timeout-reversal.json`
  - **TC-052417** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052417.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052417.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052417.step2.timeout-reversal.json`
  - **TC-052418** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052418.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052418.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052418.step2.split-tender.json`
  - **TC-052419** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052419.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052419.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052419.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052419.step3.purchase.json`
  - **TC-052420** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052420.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052420.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052420.step2.timeout-reversal.json`
  - **TC-052421** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052421.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052421.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052421.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052421.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052421.step4.timeout-reversal.json`
  - **TC-052422** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052422.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052422.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052422.step2.totals.json`
  - **TC-052424** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052424.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052425** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052425.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052426** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052426.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052437** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052437.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052375** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052375.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052376** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052376.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052377** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052377.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052378** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052378.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052379** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052379.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052381** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052381.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052382** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052382.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052386** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052386.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052387** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052387.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052388** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052388.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052389** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052389.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052389.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052389.step2.timeout-reversal.json`
  - **TC-052390** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052390.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052390.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052390.step2.timeout-reversal.json`
  - **TC-052391** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052391.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052391.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052391.step2.split-tender.json`
  - **TC-052392** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052392.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052392.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052392.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052392.step3.purchase.json`
  - **TC-052393** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052393.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052393.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052393.step2.timeout-reversal.json`
  - **TC-052394** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052394.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052394.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052394.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052394.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052394.step4.timeout-reversal.json`
  - **TC-052395** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052395.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052395.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052395.step2.totals.json`
  - **TC-052398** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052398.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052399** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052399.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052400** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052400.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052401** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052401.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052402** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052402.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052403** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052403.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052404** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052404.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052435** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052435.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052436** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052436.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052431** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052431.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052432** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052432.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052432.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052432.step2.totals.json`
  - **TC-052433** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052433.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052427** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052427.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052428** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052428.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052428.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052428.step2.totals.json`
  - **TC-052430** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052430.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052430.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052430.step2.void-return.json`
  - **TC-052434** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052434.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
