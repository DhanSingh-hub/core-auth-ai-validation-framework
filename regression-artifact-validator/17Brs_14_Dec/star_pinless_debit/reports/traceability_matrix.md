# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-a9d0a316ac` · Filter `pinless-cardtype-fix` · Selection `{"network": ["STAR"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T10:50:36.604847+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T10:50:38.959031+00:00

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
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051549 |  | PASS | test_data/TD-TC-051549.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051551 |  | PASS | test_data/TD-TC-051551.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051552 |  | PASS | test_data/TD-TC-051552.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051553 |  | PASS | test_data/TD-TC-051553.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051555 |  | PASS | test_data/TD-TC-051555.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051556 |  | PASS | test_data/TD-TC-051556.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051560 |  | PASS | step 1: test_data/TD-TC-051560.step1.purchase.json; step 2: test_data/TD-TC-051560.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051561 |  | PASS | step 1: test_data/TD-TC-051561.step1.purchase.json; step 2: test_data/TD-TC-051561.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051562 |  | PASS | step 1: test_data/TD-TC-051562.step1.purchase.json; step 2: test_data/TD-TC-051562.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051563 |  | PASS | step 1: test_data/TD-TC-051563.step1.purchase.json; step 2: test_data/TD-TC-051563.step2.timeout-reversal.json; step 3: test_data/TD-TC-051563.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051564 |  | PASS | step 1: test_data/TD-TC-051564.step1.purchase.json; step 2: test_data/TD-TC-051564.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051565 |  | PASS | step 1: test_data/TD-TC-051565.step1.purchase.json; step 2: test_data/TD-TC-051565.step2.timeout-reversal.json; step 3: test_data/TD-TC-051565.step3.timeout-reversal.json; step 4: test_data/TD-TC-051565.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051566 |  | PASS | step 1: test_data/TD-TC-051566.step1.purchase.json; step 2: test_data/TD-TC-051566.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051568 |  | PASS | test_data/TD-TC-051568.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051569 |  | PASS | test_data/TD-TC-051569.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051570 |  | PASS | test_data/TD-TC-051570.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051469 |  | PASS | test_data/TD-TC-051469.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051470 |  | PASS | test_data/TD-TC-051470.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051471 |  | PASS | test_data/TD-TC-051471.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051472 |  | PASS | test_data/TD-TC-051472.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051473 |  | PASS | test_data/TD-TC-051473.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051474 |  | PASS | test_data/TD-TC-051474.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051475 |  | PASS | test_data/TD-TC-051475.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051476 |  | PASS | test_data/TD-TC-051476.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051477 |  | PASS | test_data/TD-TC-051477.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051478 |  | PASS | test_data/TD-TC-051478.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051479 |  | PASS | test_data/TD-TC-051479.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051480 |  | PASS | test_data/TD-TC-051480.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051481 |  | PASS | test_data/TD-TC-051481.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051482 |  | PASS | step 1: test_data/TD-TC-051482.step1.purchase.json; step 2: test_data/TD-TC-051482.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051483 |  | PASS | step 1: test_data/TD-TC-051483.step1.purchase.json; step 2: test_data/TD-TC-051483.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051484 |  | PASS | step 1: test_data/TD-TC-051484.step1.purchase.json; step 2: test_data/TD-TC-051484.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051485 |  | PASS | step 1: test_data/TD-TC-051485.step1.purchase.json; step 2: test_data/TD-TC-051485.step2.timeout-reversal.json; step 3: test_data/TD-TC-051485.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051486 |  | PASS | step 1: test_data/TD-TC-051486.step1.purchase.json; step 2: test_data/TD-TC-051486.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051487 |  | PASS | step 1: test_data/TD-TC-051487.step1.purchase.json; step 2: test_data/TD-TC-051487.step2.timeout-reversal.json; step 3: test_data/TD-TC-051487.step3.timeout-reversal.json; step 4: test_data/TD-TC-051487.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051488 |  | PASS | step 1: test_data/TD-TC-051488.step1.purchase.json; step 2: test_data/TD-TC-051488.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051489 |  | PASS | test_data/TD-TC-051489.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051491 |  | PASS | test_data/TD-TC-051491.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051492 |  | PASS | test_data/TD-TC-051492.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051493 |  | PASS | test_data/TD-TC-051493.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051613 |  | PASS | test_data/TD-TC-051613.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051615 |  | PASS | test_data/TD-TC-051615.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051616 |  | PASS | test_data/TD-TC-051616.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051494 |  | PASS | test_data/TD-TC-051494.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051495 |  | PASS | test_data/TD-TC-051495.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051496 |  | PASS | test_data/TD-TC-051496.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051497 |  | PASS | test_data/TD-TC-051497.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051498 |  | PASS | test_data/TD-TC-051498.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051499 |  | PASS | test_data/TD-TC-051499.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051500 |  | PASS | test_data/TD-TC-051500.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051501 |  | PASS | test_data/TD-TC-051501.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051502 |  | PASS | test_data/TD-TC-051502.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051503 |  | PASS | test_data/TD-TC-051503.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051504 |  | PASS | test_data/TD-TC-051504.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051505 |  | PASS | test_data/TD-TC-051505.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051506 |  | PASS | step 1: test_data/TD-TC-051506.step1.purchase.json; step 2: test_data/TD-TC-051506.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051507 |  | PASS | step 1: test_data/TD-TC-051507.step1.purchase.json; step 2: test_data/TD-TC-051507.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051508 |  | PASS | step 1: test_data/TD-TC-051508.step1.purchase.json; step 2: test_data/TD-TC-051508.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051509 |  | PASS | step 1: test_data/TD-TC-051509.step1.purchase.json; step 2: test_data/TD-TC-051509.step2.timeout-reversal.json; step 3: test_data/TD-TC-051509.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051510 |  | PASS | step 1: test_data/TD-TC-051510.step1.purchase.json; step 2: test_data/TD-TC-051510.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051511 |  | PASS | step 1: test_data/TD-TC-051511.step1.purchase.json; step 2: test_data/TD-TC-051511.step2.timeout-reversal.json; step 3: test_data/TD-TC-051511.step3.timeout-reversal.json; step 4: test_data/TD-TC-051511.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051512 |  | PASS | step 1: test_data/TD-TC-051512.step1.purchase.json; step 2: test_data/TD-TC-051512.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051513 |  | PASS | test_data/TD-TC-051513.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051515 |  | PASS | test_data/TD-TC-051515.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051516 |  | PASS | test_data/TD-TC-051516.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051517 |  | PASS | test_data/TD-TC-051517.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051612 |  | PASS | test_data/TD-TC-051612.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051617 |  | PASS | test_data/TD-TC-051617.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051572 |  | PASS | test_data/TD-TC-051572.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051574 |  | PASS | test_data/TD-TC-051574.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051575 |  | PASS | test_data/TD-TC-051575.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051576 |  | PASS | test_data/TD-TC-051576.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051578 |  | PASS | test_data/TD-TC-051578.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051579 |  | PASS | test_data/TD-TC-051579.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051583 |  | PASS | step 1: test_data/TD-TC-051583.step1.purchase.json; step 2: test_data/TD-TC-051583.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051584 |  | PASS | step 1: test_data/TD-TC-051584.step1.purchase.json; step 2: test_data/TD-TC-051584.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051585 |  | PASS | step 1: test_data/TD-TC-051585.step1.purchase.json; step 2: test_data/TD-TC-051585.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051586 |  | PASS | step 1: test_data/TD-TC-051586.step1.purchase.json; step 2: test_data/TD-TC-051586.step2.timeout-reversal.json; step 3: test_data/TD-TC-051586.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051587 |  | PASS | step 1: test_data/TD-TC-051587.step1.purchase.json; step 2: test_data/TD-TC-051587.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051588 |  | PASS | step 1: test_data/TD-TC-051588.step1.purchase.json; step 2: test_data/TD-TC-051588.step2.timeout-reversal.json; step 3: test_data/TD-TC-051588.step3.timeout-reversal.json; step 4: test_data/TD-TC-051588.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051589 |  | PASS | step 1: test_data/TD-TC-051589.step1.purchase.json; step 2: test_data/TD-TC-051589.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051591 |  | PASS | test_data/TD-TC-051591.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051592 |  | PASS | test_data/TD-TC-051592.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051593 |  | PASS | test_data/TD-TC-051593.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051518 |  | PASS | test_data/TD-TC-051518.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051519 |  | PASS | test_data/TD-TC-051519.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051520 |  | PASS | test_data/TD-TC-051520.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051521 |  | PASS | test_data/TD-TC-051521.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051522 |  | PASS | test_data/TD-TC-051522.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051524 |  | PASS | test_data/TD-TC-051524.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051525 |  | PASS | test_data/TD-TC-051525.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051529 |  | PASS | test_data/TD-TC-051529.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051530 |  | PASS | test_data/TD-TC-051530.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051531 |  | PASS | test_data/TD-TC-051531.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051532 |  | PASS | step 1: test_data/TD-TC-051532.step1.purchase.json; step 2: test_data/TD-TC-051532.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051533 |  | PASS | step 1: test_data/TD-TC-051533.step1.purchase.json; step 2: test_data/TD-TC-051533.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051534 |  | PASS | step 1: test_data/TD-TC-051534.step1.purchase.json; step 2: test_data/TD-TC-051534.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051535 |  | PASS | step 1: test_data/TD-TC-051535.step1.purchase.json; step 2: test_data/TD-TC-051535.step2.timeout-reversal.json; step 3: test_data/TD-TC-051535.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051536 |  | PASS | step 1: test_data/TD-TC-051536.step1.purchase.json; step 2: test_data/TD-TC-051536.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051537 |  | PASS | step 1: test_data/TD-TC-051537.step1.purchase.json; step 2: test_data/TD-TC-051537.step2.timeout-reversal.json; step 3: test_data/TD-TC-051537.step3.timeout-reversal.json; step 4: test_data/TD-TC-051537.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051538 |  | PASS | step 1: test_data/TD-TC-051538.step1.purchase.json; step 2: test_data/TD-TC-051538.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051541 |  | PASS | test_data/TD-TC-051541.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051542 |  | PASS | test_data/TD-TC-051542.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051544 |  | PASS | test_data/TD-TC-051544.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051545 |  | PASS | test_data/TD-TC-051545.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051546 |  | PASS | test_data/TD-TC-051546.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051547 |  | PASS | test_data/TD-TC-051547.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051548 |  | PASS | test_data/TD-TC-051548.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051605 |  | PASS | test_data/TD-TC-051605.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051606 |  | PASS | step 1: test_data/TD-TC-051606.step1.return.json; step 2: test_data/TD-TC-051606.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051607 |  | PASS | test_data/TD-TC-051607.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-051595 |  | PASS | test_data/TD-TC-051595.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-051596 |  | PASS | step 1: test_data/TD-TC-051596.step1.return.json; step 2: test_data/TD-TC-051596.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051598 |  | PASS | test_data/TD-TC-051598.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051599 |  | PASS | step 1: test_data/TD-TC-051599.step1.return.json; step 2: test_data/TD-TC-051599.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051611 |  | PASS | test_data/TD-TC-051611.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051614 |  | PASS | test_data/TD-TC-051614.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-051608 |  | PASS | test_data/TD-TC-051608.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-051609 |  | PASS | step 1: test_data/TD-TC-051609.step1.return.json; step 2: test_data/TD-TC-051609.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-051610 |  | PASS | test_data/TD-TC-051610.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051601 |  | PASS | test_data/TD-TC-051601.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051602 |  | PASS | step 1: test_data/TD-TC-051602.step1.return.json; step 2: test_data/TD-TC-051602.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-051604 |  | PASS | step 1: test_data/TD-TC-051604.step1.return.json; step 2: test_data/TD-TC-051604.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-DC060729 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 STAR PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051549** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051549.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051551** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051551.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051552** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051552.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051553** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051553.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051555** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051555.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051556** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051556.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051560** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051560.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051560.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051560.step2.timeout-reversal.json`
  - **TC-051561** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051561.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051561.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051561.step2.timeout-reversal.json`
  - **TC-051562** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051562.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051562.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051562.step2.split-tender.json`
  - **TC-051563** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051563.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051563.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051563.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051563.step3.purchase.json`
  - **TC-051564** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051564.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051564.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051564.step2.timeout-reversal.json`
  - **TC-051565** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051565.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051565.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051565.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051565.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051565.step4.timeout-reversal.json`
  - **TC-051566** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051566.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051566.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051566.step2.totals.json`
  - **TC-051568** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051568.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051569** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051569.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051570** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051570.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051469** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051469.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051470** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051470.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051471** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051471.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051472** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051472.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051473** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051473.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051474** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051474.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051475** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051475.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051476** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051476.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051477** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051477.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051478** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051478.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051479** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051479.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051480** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051480.json` — 4 segments, 37 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051481** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051481.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051482** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051482.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051482.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051482.step2.timeout-reversal.json`
  - **TC-051483** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051483.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051483.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051483.step2.timeout-reversal.json`
  - **TC-051484** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051484.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051484.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051484.step2.split-tender.json`
  - **TC-051485** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051485.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051485.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051485.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051485.step3.purchase.json`
  - **TC-051486** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051486.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051486.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051486.step2.timeout-reversal.json`
  - **TC-051487** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051487.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051487.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051487.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051487.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051487.step4.timeout-reversal.json`
  - **TC-051488** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051488.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051488.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051488.step2.totals.json`
  - **TC-051489** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051489.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051491** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051491.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051492** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051492.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051493** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051493.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051613** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051613.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
  - **TC-051615** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051615.json` — 3 segments, 26 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051616** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051616.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051494** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051494.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051495** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051495.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051496** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051496.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051497** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051497.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051498** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051498.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051499** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051499.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051500** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051500.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051501** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051501.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051502** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051502.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051503** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051503.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051504** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051504.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051505** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051505.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051506** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051506.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051506.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051506.step2.timeout-reversal.json`
  - **TC-051507** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051507.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051507.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051507.step2.timeout-reversal.json`
  - **TC-051508** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051508.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051508.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051508.step2.split-tender.json`
  - **TC-051509** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051509.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051509.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051509.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051509.step3.purchase.json`
  - **TC-051510** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051510.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051510.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051510.step2.timeout-reversal.json`
  - **TC-051511** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051511.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051511.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051511.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051511.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051511.step4.timeout-reversal.json`
  - **TC-051512** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051512.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051512.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051512.step2.totals.json`
  - **TC-051513** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051513.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051515** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051515.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051516** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051516.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051517** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051517.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051612** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051612.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-051617** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051617.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 06152514307` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051572** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051572.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051574** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051574.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051575** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051575.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051576** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051576.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051578** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051578.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051579** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051579.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051583** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051583.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051583.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051583.step2.timeout-reversal.json`
  - **TC-051584** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051584.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051584.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051584.step2.timeout-reversal.json`
  - **TC-051585** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051585.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051585.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051585.step2.split-tender.json`
  - **TC-051586** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051586.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051586.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051586.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051586.step3.purchase.json`
  - **TC-051587** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051587.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051587.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051587.step2.timeout-reversal.json`
  - **TC-051588** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051588.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051588.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051588.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051588.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051588.step4.timeout-reversal.json`
  - **TC-051589** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051589.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051589.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051589.step2.totals.json`
  - **TC-051591** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051591.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051592** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051592.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051593** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-051593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051593.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051518** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051518.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051519** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051519.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051520** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051520.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051521** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051521.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051522** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051522.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051524** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051524.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051525** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051525.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051529** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051529.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051530** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051530.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051531** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051531.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051532** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051532.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051532.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051532.step2.timeout-reversal.json`
  - **TC-051533** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051533.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051533.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051533.step2.timeout-reversal.json`
  - **TC-051534** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051534.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051534.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051534.step2.split-tender.json`
  - **TC-051535** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051535.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051535.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051535.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051535.step3.purchase.json`
  - **TC-051536** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051536.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051536.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051536.step2.timeout-reversal.json`
  - **TC-051537** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051537.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051537.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051537.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051537.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051537.step4.timeout-reversal.json`
  - **TC-051538** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051538.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051538.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051538.step2.totals.json`
  - **TC-051541** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051541.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051542** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051542.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051544** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051544.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051545** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051545.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051546** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051546.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051547** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051547.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051548** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051548.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051605** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051605.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051606** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051606.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051606.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051606.step2.totals.json`
  - **TC-051607** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051607.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051595** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051595.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051596** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051596.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051596.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051596.step2.totals.json`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051598** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051598.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051599** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051599.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051599.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051599.step2.totals.json`
  - **TC-051611** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051611.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
  - **TC-051614** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051614.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051608** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback — TC-051608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051608.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051609** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback — TC-051609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051609.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051609.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051609.step2.totals.json`
  - **TC-051610** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback — TC-051610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051610.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051601** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051601.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051602** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051602.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051602.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051602.step2.totals.json`
  - **TC-051604** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051604.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051604.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-051604.step2.void-return.json`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
