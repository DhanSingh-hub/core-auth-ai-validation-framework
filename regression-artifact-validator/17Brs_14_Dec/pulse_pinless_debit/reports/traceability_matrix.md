# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-677754811a` · Filter `pinless-cardtype-fix` · Selection `{"network": ["PULSE"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T10:46:49.420638+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T10:46:52.208363+00:00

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
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051400 |  | PASS | test_data/TD-TC-051400.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051402 |  | PASS | test_data/TD-TC-051402.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051403 |  | PASS | test_data/TD-TC-051403.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051404 |  | PASS | test_data/TD-TC-051404.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051406 |  | PASS | test_data/TD-TC-051406.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051407 |  | PASS | test_data/TD-TC-051407.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051411 |  | PASS | step 1: test_data/TD-TC-051411.step1.purchase.json; step 2: test_data/TD-TC-051411.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051412 |  | PASS | step 1: test_data/TD-TC-051412.step1.purchase.json; step 2: test_data/TD-TC-051412.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051413 |  | PASS | step 1: test_data/TD-TC-051413.step1.purchase.json; step 2: test_data/TD-TC-051413.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051414 |  | PASS | step 1: test_data/TD-TC-051414.step1.purchase.json; step 2: test_data/TD-TC-051414.step2.timeout-reversal.json; step 3: test_data/TD-TC-051414.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051415 |  | PASS | step 1: test_data/TD-TC-051415.step1.purchase.json; step 2: test_data/TD-TC-051415.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051416 |  | PASS | step 1: test_data/TD-TC-051416.step1.purchase.json; step 2: test_data/TD-TC-051416.step2.timeout-reversal.json; step 3: test_data/TD-TC-051416.step3.timeout-reversal.json; step 4: test_data/TD-TC-051416.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051417 |  | PASS | step 1: test_data/TD-TC-051417.step1.purchase.json; step 2: test_data/TD-TC-051417.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051419 |  | PASS | test_data/TD-TC-051419.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051420 |  | PASS | test_data/TD-TC-051420.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051421 |  | PASS | test_data/TD-TC-051421.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051320 |  | PASS | test_data/TD-TC-051320.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051321 |  | PASS | test_data/TD-TC-051321.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051322 |  | PASS | test_data/TD-TC-051322.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051323 |  | PASS | test_data/TD-TC-051323.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051324 |  | PASS | test_data/TD-TC-051324.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051325 |  | PASS | test_data/TD-TC-051325.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051326 |  | PASS | test_data/TD-TC-051326.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051327 |  | PASS | test_data/TD-TC-051327.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051328 |  | PASS | test_data/TD-TC-051328.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051329 |  | PASS | test_data/TD-TC-051329.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051330 |  | PASS | test_data/TD-TC-051330.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051331 |  | PASS | test_data/TD-TC-051331.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051332 |  | PASS | test_data/TD-TC-051332.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051333 |  | PASS | step 1: test_data/TD-TC-051333.step1.purchase.json; step 2: test_data/TD-TC-051333.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051334 |  | PASS | step 1: test_data/TD-TC-051334.step1.purchase.json; step 2: test_data/TD-TC-051334.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051335 |  | PASS | step 1: test_data/TD-TC-051335.step1.purchase.json; step 2: test_data/TD-TC-051335.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051336 |  | PASS | step 1: test_data/TD-TC-051336.step1.purchase.json; step 2: test_data/TD-TC-051336.step2.timeout-reversal.json; step 3: test_data/TD-TC-051336.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051337 |  | PASS | step 1: test_data/TD-TC-051337.step1.purchase.json; step 2: test_data/TD-TC-051337.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051338 |  | PASS | step 1: test_data/TD-TC-051338.step1.purchase.json; step 2: test_data/TD-TC-051338.step2.timeout-reversal.json; step 3: test_data/TD-TC-051338.step3.timeout-reversal.json; step 4: test_data/TD-TC-051338.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051339 |  | PASS | step 1: test_data/TD-TC-051339.step1.purchase.json; step 2: test_data/TD-TC-051339.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051340 |  | PASS | test_data/TD-TC-051340.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051342 |  | PASS | test_data/TD-TC-051342.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051343 |  | PASS | test_data/TD-TC-051343.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051344 |  | PASS | test_data/TD-TC-051344.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051464 |  | PASS | test_data/TD-TC-051464.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051466 |  | PASS | test_data/TD-TC-051466.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051467 |  | PASS | test_data/TD-TC-051467.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051345 |  | PASS | test_data/TD-TC-051345.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051346 |  | PASS | test_data/TD-TC-051346.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051347 |  | PASS | test_data/TD-TC-051347.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051348 |  | PASS | test_data/TD-TC-051348.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051349 |  | PASS | test_data/TD-TC-051349.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051350 |  | PASS | test_data/TD-TC-051350.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051351 |  | PASS | test_data/TD-TC-051351.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051352 |  | PASS | test_data/TD-TC-051352.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051353 |  | PASS | test_data/TD-TC-051353.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051354 |  | PASS | test_data/TD-TC-051354.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051355 |  | PASS | test_data/TD-TC-051355.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051356 |  | PASS | test_data/TD-TC-051356.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051357 |  | PASS | step 1: test_data/TD-TC-051357.step1.purchase.json; step 2: test_data/TD-TC-051357.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051358 |  | PASS | step 1: test_data/TD-TC-051358.step1.purchase.json; step 2: test_data/TD-TC-051358.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051359 |  | PASS | step 1: test_data/TD-TC-051359.step1.purchase.json; step 2: test_data/TD-TC-051359.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051360 |  | PASS | step 1: test_data/TD-TC-051360.step1.purchase.json; step 2: test_data/TD-TC-051360.step2.timeout-reversal.json; step 3: test_data/TD-TC-051360.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051361 |  | PASS | step 1: test_data/TD-TC-051361.step1.purchase.json; step 2: test_data/TD-TC-051361.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051362 |  | PASS | step 1: test_data/TD-TC-051362.step1.purchase.json; step 2: test_data/TD-TC-051362.step2.timeout-reversal.json; step 3: test_data/TD-TC-051362.step3.timeout-reversal.json; step 4: test_data/TD-TC-051362.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051363 |  | PASS | step 1: test_data/TD-TC-051363.step1.purchase.json; step 2: test_data/TD-TC-051363.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051364 |  | PASS | test_data/TD-TC-051364.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051366 |  | PASS | test_data/TD-TC-051366.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051367 |  | PASS | test_data/TD-TC-051367.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051368 |  | PASS | test_data/TD-TC-051368.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051463 |  | PASS | test_data/TD-TC-051463.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051468 |  | PASS | test_data/TD-TC-051468.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051423 |  | PASS | test_data/TD-TC-051423.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051425 |  | PASS | test_data/TD-TC-051425.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051426 |  | PASS | test_data/TD-TC-051426.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051427 |  | PASS | test_data/TD-TC-051427.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051429 |  | PASS | test_data/TD-TC-051429.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051430 |  | PASS | test_data/TD-TC-051430.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051434 |  | PASS | step 1: test_data/TD-TC-051434.step1.purchase.json; step 2: test_data/TD-TC-051434.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051435 |  | PASS | step 1: test_data/TD-TC-051435.step1.purchase.json; step 2: test_data/TD-TC-051435.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051436 |  | PASS | step 1: test_data/TD-TC-051436.step1.purchase.json; step 2: test_data/TD-TC-051436.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051437 |  | PASS | step 1: test_data/TD-TC-051437.step1.purchase.json; step 2: test_data/TD-TC-051437.step2.timeout-reversal.json; step 3: test_data/TD-TC-051437.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051438 |  | PASS | step 1: test_data/TD-TC-051438.step1.purchase.json; step 2: test_data/TD-TC-051438.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051439 |  | PASS | step 1: test_data/TD-TC-051439.step1.purchase.json; step 2: test_data/TD-TC-051439.step2.timeout-reversal.json; step 3: test_data/TD-TC-051439.step3.timeout-reversal.json; step 4: test_data/TD-TC-051439.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051440 |  | PASS | step 1: test_data/TD-TC-051440.step1.purchase.json; step 2: test_data/TD-TC-051440.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051442 |  | PASS | test_data/TD-TC-051442.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051443 |  | PASS | test_data/TD-TC-051443.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051444 |  | PASS | test_data/TD-TC-051444.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051369 |  | PASS | test_data/TD-TC-051369.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051370 |  | PASS | test_data/TD-TC-051370.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051371 |  | PASS | test_data/TD-TC-051371.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051372 |  | PASS | test_data/TD-TC-051372.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051373 |  | PASS | test_data/TD-TC-051373.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051375 |  | PASS | test_data/TD-TC-051375.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051376 |  | PASS | test_data/TD-TC-051376.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051380 |  | PASS | test_data/TD-TC-051380.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051381 |  | PASS | test_data/TD-TC-051381.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051382 |  | PASS | test_data/TD-TC-051382.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051383 |  | PASS | step 1: test_data/TD-TC-051383.step1.purchase.json; step 2: test_data/TD-TC-051383.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051384 |  | PASS | step 1: test_data/TD-TC-051384.step1.purchase.json; step 2: test_data/TD-TC-051384.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051385 |  | PASS | step 1: test_data/TD-TC-051385.step1.purchase.json; step 2: test_data/TD-TC-051385.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051386 |  | PASS | step 1: test_data/TD-TC-051386.step1.purchase.json; step 2: test_data/TD-TC-051386.step2.timeout-reversal.json; step 3: test_data/TD-TC-051386.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051387 |  | PASS | step 1: test_data/TD-TC-051387.step1.purchase.json; step 2: test_data/TD-TC-051387.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051388 |  | PASS | step 1: test_data/TD-TC-051388.step1.purchase.json; step 2: test_data/TD-TC-051388.step2.timeout-reversal.json; step 3: test_data/TD-TC-051388.step3.timeout-reversal.json; step 4: test_data/TD-TC-051388.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051389 |  | PASS | step 1: test_data/TD-TC-051389.step1.purchase.json; step 2: test_data/TD-TC-051389.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051392 |  | PASS | test_data/TD-TC-051392.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051393 |  | PASS | test_data/TD-TC-051393.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051395 |  | PASS | test_data/TD-TC-051395.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051396 |  | PASS | test_data/TD-TC-051396.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051397 |  | PASS | test_data/TD-TC-051397.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051398 |  | PASS | test_data/TD-TC-051398.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051399 |  | PASS | test_data/TD-TC-051399.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051456 |  | PASS | test_data/TD-TC-051456.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051457 |  | PASS | step 1: test_data/TD-TC-051457.step1.return.json; step 2: test_data/TD-TC-051457.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051458 |  | PASS | test_data/TD-TC-051458.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-051446 |  | PASS | test_data/TD-TC-051446.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-051447 |  | PASS | step 1: test_data/TD-TC-051447.step1.return.json; step 2: test_data/TD-TC-051447.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051449 |  | PASS | test_data/TD-TC-051449.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051450 |  | PASS | step 1: test_data/TD-TC-051450.step1.return.json; step 2: test_data/TD-TC-051450.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051462 |  | PASS | test_data/TD-TC-051462.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051465 |  | PASS | test_data/TD-TC-051465.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-051459 |  | PASS | test_data/TD-TC-051459.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-051460 |  | PASS | step 1: test_data/TD-TC-051460.step1.return.json; step 2: test_data/TD-TC-051460.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-051461 |  | PASS | test_data/TD-TC-051461.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-051452 |  | PASS | test_data/TD-TC-051452.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-051453 |  | PASS | step 1: test_data/TD-TC-051453.step1.return.json; step 2: test_data/TD-TC-051453.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-051455 |  | PASS | step 1: test_data/TD-TC-051455.step1.return.json; step 2: test_data/TD-TC-051455.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-B53C14E0 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 PULSE PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051400** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051400.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051402** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051402.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051403** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051403.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051404** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051404.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051406** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051406.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051407** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051407.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051411** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051411.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051411.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051411.step2.timeout-reversal.json`
  - **TC-051412** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051412.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051412.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051412.step2.timeout-reversal.json`
  - **TC-051413** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051413.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051413.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051413.step2.split-tender.json`
  - **TC-051414** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051414.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051414.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051414.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051414.step3.purchase.json`
  - **TC-051415** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051415.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051415.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051415.step2.timeout-reversal.json`
  - **TC-051416** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051416.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051416.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051416.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051416.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051416.step4.timeout-reversal.json`
  - **TC-051417** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051417.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051417.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051417.step2.totals.json`
  - **TC-051419** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051419.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051420** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051420.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051421** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051421.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051320** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051320.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051321** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051321.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051322** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051322.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051323** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051323.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051324** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051324.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051325** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051325.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051326** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051326.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051327** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051327.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051328** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051328.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051329** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051329.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051330** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051330.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051331** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051331.json` — 4 segments, 37 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051332** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051332.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051333** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051333.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051333.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051333.step2.timeout-reversal.json`
  - **TC-051334** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051334.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051334.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051334.step2.timeout-reversal.json`
  - **TC-051335** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051335.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051335.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051335.step2.split-tender.json`
  - **TC-051336** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051336.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051336.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051336.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051336.step3.purchase.json`
  - **TC-051337** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051337.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051337.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051337.step2.timeout-reversal.json`
  - **TC-051338** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051338.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051338.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051338.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051338.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051338.step4.timeout-reversal.json`
  - **TC-051339** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051339.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051339.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051339.step2.totals.json`
  - **TC-051340** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051340.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051342** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051342.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051343** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051343.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051344** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051344.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051464** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051464.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
  - **TC-051466** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051466.json` — 3 segments, 26 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051467** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051467.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051345** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051345.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051346** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051346.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051347** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051347.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051348** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051348.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051349** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051349.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051350** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051350.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051351** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051351.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051352** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051352.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051353** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051353.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051354** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051354.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051355** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051355.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051356** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051356.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051357** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051357.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051357.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051357.step2.timeout-reversal.json`
  - **TC-051358** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051358.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051358.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051358.step2.timeout-reversal.json`
  - **TC-051359** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051359.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051359.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051359.step2.split-tender.json`
  - **TC-051360** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051360.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051360.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051360.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051360.step3.purchase.json`
  - **TC-051361** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051361.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051361.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051361.step2.timeout-reversal.json`
  - **TC-051362** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051362.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051362.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051362.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051362.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051362.step4.timeout-reversal.json`
  - **TC-051363** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051363.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051363.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051363.step2.totals.json`
  - **TC-051364** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051364.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051366** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051366.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051367** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051367.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051368** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051368.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051463** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051463.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-051468** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051468.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 06152514307` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051423** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051423.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051425** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051425.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051426** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051426.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051427** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051427.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051429** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051429.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051430** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051430.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051434** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051434.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051434.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051434.step2.timeout-reversal.json`
  - **TC-051435** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051435.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051435.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051435.step2.timeout-reversal.json`
  - **TC-051436** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051436.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051436.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051436.step2.split-tender.json`
  - **TC-051437** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051437.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051437.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051437.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051437.step3.purchase.json`
  - **TC-051438** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051438.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051438.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051438.step2.timeout-reversal.json`
  - **TC-051439** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051439.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051439.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051439.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051439.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051439.step4.timeout-reversal.json`
  - **TC-051440** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051440.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051440.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051440.step2.totals.json`
  - **TC-051442** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051442.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051443** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051443.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051444** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-051444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051444.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051369** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051369.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051370** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051370.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051371** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051371.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051372** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051372.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051373** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051373.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051375** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051375.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051376** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051376.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051380** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051380.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051381** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051381.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051382** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051382.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051383** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051383.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051383.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051383.step2.timeout-reversal.json`
  - **TC-051384** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051384.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051384.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051384.step2.timeout-reversal.json`
  - **TC-051385** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051385.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051385.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051385.step2.split-tender.json`
  - **TC-051386** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051386.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051386.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051386.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051386.step3.purchase.json`
  - **TC-051387** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051387.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051387.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051387.step2.timeout-reversal.json`
  - **TC-051388** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051388.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051388.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051388.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051388.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051388.step4.timeout-reversal.json`
  - **TC-051389** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051389.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051389.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051389.step2.totals.json`
  - **TC-051392** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051392.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051393** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051393.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051395** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051395.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051396** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051396.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051397** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051397.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051398** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051398.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051399** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051399.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051456** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051456.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051457** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051457.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051457.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051457.step2.totals.json`
  - **TC-051458** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051458.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051446** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051446.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051447** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051447.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051447.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051447.step2.totals.json`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051449** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051449.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051450** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051450.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051450.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051450.step2.totals.json`
  - **TC-051462** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051462.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
  - **TC-051465** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051465.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051459** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback — TC-051459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051459.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051460** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback — TC-051460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051460.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051460.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051460.step2.totals.json`
  - **TC-051461** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback — TC-051461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051461.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051452** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051452.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051453** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051453.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051453.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051453.step2.totals.json`
  - **TC-051455** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051455.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051455.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-051455.step2.void-return.json`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
