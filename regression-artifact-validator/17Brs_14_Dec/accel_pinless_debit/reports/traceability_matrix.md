# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-4d79f7fc6e` · Filter `pinless-cardtype-fix` · Selection `{"network": ["ACCEL"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T10:54:22.620628+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T10:54:25.492345+00:00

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
| Total scenarios / test cases | 75 / 121 |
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
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051695 |  | PASS | test_data/TD-TC-051695.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051697 |  | PASS | test_data/TD-TC-051697.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051698 |  | PASS | test_data/TD-TC-051698.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051699 |  | PASS | test_data/TD-TC-051699.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051701 |  | PASS | test_data/TD-TC-051701.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051702 |  | PASS | test_data/TD-TC-051702.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051706 |  | PASS | step 1: test_data/TD-TC-051706.step1.purchase.json; step 2: test_data/TD-TC-051706.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051707 |  | PASS | step 1: test_data/TD-TC-051707.step1.purchase.json; step 2: test_data/TD-TC-051707.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051708 |  | PASS | step 1: test_data/TD-TC-051708.step1.purchase.json; step 2: test_data/TD-TC-051708.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051709 |  | PASS | step 1: test_data/TD-TC-051709.step1.purchase.json; step 2: test_data/TD-TC-051709.step2.timeout-reversal.json; step 3: test_data/TD-TC-051709.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051710 |  | PASS | step 1: test_data/TD-TC-051710.step1.purchase.json; step 2: test_data/TD-TC-051710.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051711 |  | PASS | step 1: test_data/TD-TC-051711.step1.purchase.json; step 2: test_data/TD-TC-051711.step2.timeout-reversal.json; step 3: test_data/TD-TC-051711.step3.timeout-reversal.json; step 4: test_data/TD-TC-051711.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051712 |  | PASS | step 1: test_data/TD-TC-051712.step1.purchase.json; step 2: test_data/TD-TC-051712.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051714 |  | PASS | test_data/TD-TC-051714.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051715 |  | PASS | test_data/TD-TC-051715.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051716 |  | PASS | test_data/TD-TC-051716.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051618 |  | PASS | test_data/TD-TC-051618.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051619 |  | PASS | test_data/TD-TC-051619.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051620 |  | PASS | test_data/TD-TC-051620.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051621 |  | PASS | test_data/TD-TC-051621.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051622 |  | PASS | test_data/TD-TC-051622.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051623 |  | PASS | test_data/TD-TC-051623.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051624 |  | PASS | test_data/TD-TC-051624.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051625 |  | PASS | test_data/TD-TC-051625.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051626 |  | PASS | test_data/TD-TC-051626.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051627 |  | PASS | test_data/TD-TC-051627.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051628 |  | PASS | test_data/TD-TC-051628.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051629 |  | PASS | test_data/TD-TC-051629.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051630 |  | PASS | test_data/TD-TC-051630.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051631 |  | PASS | step 1: test_data/TD-TC-051631.step1.purchase.json; step 2: test_data/TD-TC-051631.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051632 |  | PASS | step 1: test_data/TD-TC-051632.step1.purchase.json; step 2: test_data/TD-TC-051632.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051633 |  | PASS | step 1: test_data/TD-TC-051633.step1.purchase.json; step 2: test_data/TD-TC-051633.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051634 |  | PASS | step 1: test_data/TD-TC-051634.step1.purchase.json; step 2: test_data/TD-TC-051634.step2.timeout-reversal.json; step 3: test_data/TD-TC-051634.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051635 |  | PASS | step 1: test_data/TD-TC-051635.step1.purchase.json; step 2: test_data/TD-TC-051635.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051636 |  | PASS | step 1: test_data/TD-TC-051636.step1.purchase.json; step 2: test_data/TD-TC-051636.step2.timeout-reversal.json; step 3: test_data/TD-TC-051636.step3.timeout-reversal.json; step 4: test_data/TD-TC-051636.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051637 |  | PASS | step 1: test_data/TD-TC-051637.step1.purchase.json; step 2: test_data/TD-TC-051637.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051638 |  | PASS | test_data/TD-TC-051638.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051640 |  | PASS | test_data/TD-TC-051640.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051641 |  | PASS | test_data/TD-TC-051641.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051757 |  | PASS | test_data/TD-TC-051757.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051759 |  | PASS | test_data/TD-TC-051759.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT | business_scenario | request | TC-051760 |  | PASS | test_data/TD-TC-051760.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051642 |  | PASS | test_data/TD-TC-051642.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051643 |  | PASS | test_data/TD-TC-051643.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051644 |  | PASS | test_data/TD-TC-051644.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051645 |  | PASS | test_data/TD-TC-051645.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051646 |  | PASS | test_data/TD-TC-051646.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051647 |  | PASS | test_data/TD-TC-051647.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051648 |  | PASS | test_data/TD-TC-051648.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051649 |  | PASS | test_data/TD-TC-051649.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051650 |  | PASS | test_data/TD-TC-051650.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051651 |  | PASS | test_data/TD-TC-051651.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051652 |  | PASS | test_data/TD-TC-051652.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051653 |  | PASS | test_data/TD-TC-051653.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051654 |  | PASS | step 1: test_data/TD-TC-051654.step1.purchase.json; step 2: test_data/TD-TC-051654.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051655 |  | PASS | step 1: test_data/TD-TC-051655.step1.purchase.json; step 2: test_data/TD-TC-051655.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051656 |  | PASS | step 1: test_data/TD-TC-051656.step1.purchase.json; step 2: test_data/TD-TC-051656.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051657 |  | PASS | step 1: test_data/TD-TC-051657.step1.purchase.json; step 2: test_data/TD-TC-051657.step2.timeout-reversal.json; step 3: test_data/TD-TC-051657.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051658 |  | PASS | step 1: test_data/TD-TC-051658.step1.purchase.json; step 2: test_data/TD-TC-051658.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051659 |  | PASS | step 1: test_data/TD-TC-051659.step1.purchase.json; step 2: test_data/TD-TC-051659.step2.timeout-reversal.json; step 3: test_data/TD-TC-051659.step3.timeout-reversal.json; step 4: test_data/TD-TC-051659.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051660 |  | PASS | step 1: test_data/TD-TC-051660.step1.purchase.json; step 2: test_data/TD-TC-051660.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051661 |  | PASS | test_data/TD-TC-051661.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051663 |  | PASS | test_data/TD-TC-051663.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051664 |  | PASS | test_data/TD-TC-051664.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051756 |  | PASS | test_data/TD-TC-051756.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-051761 |  | PASS | test_data/TD-TC-051761.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051717 |  | PASS | test_data/TD-TC-051717.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051719 |  | PASS | test_data/TD-TC-051719.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051720 |  | PASS | test_data/TD-TC-051720.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051721 |  | PASS | test_data/TD-TC-051721.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051723 |  | PASS | test_data/TD-TC-051723.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051724 |  | PASS | test_data/TD-TC-051724.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051728 |  | PASS | step 1: test_data/TD-TC-051728.step1.purchase.json; step 2: test_data/TD-TC-051728.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051729 |  | PASS | step 1: test_data/TD-TC-051729.step1.purchase.json; step 2: test_data/TD-TC-051729.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051730 |  | PASS | step 1: test_data/TD-TC-051730.step1.purchase.json; step 2: test_data/TD-TC-051730.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051731 |  | PASS | step 1: test_data/TD-TC-051731.step1.purchase.json; step 2: test_data/TD-TC-051731.step2.timeout-reversal.json; step 3: test_data/TD-TC-051731.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051732 |  | PASS | step 1: test_data/TD-TC-051732.step1.purchase.json; step 2: test_data/TD-TC-051732.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051733 |  | PASS | step 1: test_data/TD-TC-051733.step1.purchase.json; step 2: test_data/TD-TC-051733.step2.timeout-reversal.json; step 3: test_data/TD-TC-051733.step3.timeout-reversal.json; step 4: test_data/TD-TC-051733.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051734 |  | PASS | step 1: test_data/TD-TC-051734.step1.purchase.json; step 2: test_data/TD-TC-051734.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051736 |  | PASS | test_data/TD-TC-051736.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051737 |  | PASS | test_data/TD-TC-051737.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-051738 |  | PASS | test_data/TD-TC-051738.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051665 |  | PASS | test_data/TD-TC-051665.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051666 |  | PASS | test_data/TD-TC-051666.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051667 |  | PASS | test_data/TD-TC-051667.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051668 |  | PASS | test_data/TD-TC-051668.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051669 |  | PASS | test_data/TD-TC-051669.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051671 |  | PASS | test_data/TD-TC-051671.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051672 |  | PASS | test_data/TD-TC-051672.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051676 |  | PASS | test_data/TD-TC-051676.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051677 |  | PASS | test_data/TD-TC-051677.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051678 |  | PASS | test_data/TD-TC-051678.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051679 |  | PASS | step 1: test_data/TD-TC-051679.step1.purchase.json; step 2: test_data/TD-TC-051679.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051680 |  | PASS | step 1: test_data/TD-TC-051680.step1.purchase.json; step 2: test_data/TD-TC-051680.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051681 |  | PASS | step 1: test_data/TD-TC-051681.step1.purchase.json; step 2: test_data/TD-TC-051681.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051682 |  | PASS | step 1: test_data/TD-TC-051682.step1.purchase.json; step 2: test_data/TD-TC-051682.step2.timeout-reversal.json; step 3: test_data/TD-TC-051682.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051683 |  | PASS | step 1: test_data/TD-TC-051683.step1.purchase.json; step 2: test_data/TD-TC-051683.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051684 |  | PASS | step 1: test_data/TD-TC-051684.step1.purchase.json; step 2: test_data/TD-TC-051684.step2.timeout-reversal.json; step 3: test_data/TD-TC-051684.step3.timeout-reversal.json; step 4: test_data/TD-TC-051684.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051685 |  | PASS | step 1: test_data/TD-TC-051685.step1.purchase.json; step 2: test_data/TD-TC-051685.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051688 |  | PASS | test_data/TD-TC-051688.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051689 |  | PASS | test_data/TD-TC-051689.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051690 |  | PASS | test_data/TD-TC-051690.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051691 |  | PASS | test_data/TD-TC-051691.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051692 |  | PASS | test_data/TD-TC-051692.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051693 |  | PASS | test_data/TD-TC-051693.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE | business_scenario | request | TC-051694 |  | PASS | test_data/TD-TC-051694.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051749 |  | PASS | test_data/TD-TC-051749.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051750 |  | PASS | step 1: test_data/TD-TC-051750.step1.return.json; step 2: test_data/TD-TC-051750.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-051751 |  | PASS | test_data/TD-TC-051751.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-051739 |  | PASS | test_data/TD-TC-051739.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT | business_scenario | request | TC-051740 |  | PASS | step 1: test_data/TD-TC-051740.step1.return.json; step 2: test_data/TD-TC-051740.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051742 |  | PASS | test_data/TD-TC-051742.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051743 |  | PASS | step 1: test_data/TD-TC-051743.step1.return.json; step 2: test_data/TD-TC-051743.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051755 |  | PASS | test_data/TD-TC-051755.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-051758 |  | PASS | test_data/TD-TC-051758.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-051752 |  | PASS | test_data/TD-TC-051752.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-051753 |  | PASS | step 1: test_data/TD-TC-051753.step1.return.json; step 2: test_data/TD-TC-051753.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK | business_scenario | request | TC-051754 |  | PASS | test_data/TD-TC-051754.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-051745 |  | PASS | test_data/TD-TC-051745.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-051746 |  | PASS | step 1: test_data/TD-TC-051746.step1.return.json; step 2: test_data/TD-TC-051746.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE | business_scenario | request | TC-051748 |  | PASS | step 1: test_data/TD-TC-051748.step1.return.json; step 2: test_data/TD-TC-051748.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-A60B1F08 | BUYPASS ATL105 Accel PINless POS Debit | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-A60B1F08 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Accel PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051695** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051695.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051697** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051697.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051698** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051698.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051699** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051699.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051701** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051701.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051702** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051702.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051706** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051706.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051706.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051706.step2.timeout-reversal.json`
  - **TC-051707** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051707.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051707.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051707.step2.timeout-reversal.json`
  - **TC-051708** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051708.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051708.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051708.step2.split-tender.json`
  - **TC-051709** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051709.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051709.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051709.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051709.step3.purchase.json`
  - **TC-051710** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051710.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051710.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051710.step2.timeout-reversal.json`
  - **TC-051711** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051711.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051711.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051711.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051711.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051711.step4.timeout-reversal.json`
  - **TC-051712** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051712.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051712.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051712.step2.totals.json`
  - **TC-051714** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051714.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051715** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051715.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051716** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-051716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051716.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051618** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051618.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051619** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051619.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051620** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051620.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051621** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051621.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051622** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051622.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051623** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051623.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051624** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051624.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051625** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051625.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051626** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051626.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051627** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051627.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051628** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051628.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051629** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051629.json` — 4 segments, 37 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051630** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051630.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051631** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051631.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051631.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051631.step2.timeout-reversal.json`
  - **TC-051632** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051632.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051632.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051632.step2.timeout-reversal.json`
  - **TC-051633** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051633.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051633.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051633.step2.split-tender.json`
  - **TC-051634** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051634.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051634.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051634.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051634.step3.purchase.json`
  - **TC-051635** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051635.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051635.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051635.step2.timeout-reversal.json`
  - **TC-051636** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051636.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051636.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051636.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051636.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051636.step4.timeout-reversal.json`
  - **TC-051637** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051637.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051637.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051637.step2.totals.json`
  - **TC-051638** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051638.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051640** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051640.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051641** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051641.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051757** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051757.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
  - **TC-051759** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051759.json` — 3 segments, 26 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051760** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-051760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051760.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051642** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051642.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051643** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051643.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051644** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051644.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051645** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051645.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051646** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051646.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051647** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051647.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051648** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051648.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051649** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051649.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051650** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051650.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051651** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051651.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051652** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051652.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051653** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051653.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051654** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051654.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051654.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051654.step2.timeout-reversal.json`
  - **TC-051655** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051655.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051655.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051655.step2.timeout-reversal.json`
  - **TC-051656** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051656.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051656.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051656.step2.split-tender.json`
  - **TC-051657** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051657.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051657.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051657.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051657.step3.purchase.json`
  - **TC-051658** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051658.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051658.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051658.step2.timeout-reversal.json`
  - **TC-051659** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051659.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051659.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051659.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051659.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051659.step4.timeout-reversal.json`
  - **TC-051660** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051660.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051660.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051660.step2.totals.json`
  - **TC-051661** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051661.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051663** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051663.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051664** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051664.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051756** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051756.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-051761** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-051761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051761.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 06152514307` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051717** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051717.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051719** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051719.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051720** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051720.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051721** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051721.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051723** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051723.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051724** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051724.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051728** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051728.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051728.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051728.step2.timeout-reversal.json`
  - **TC-051729** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051729.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051729.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051729.step2.timeout-reversal.json`
  - **TC-051730** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051730.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051730.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051730.step2.split-tender.json`
  - **TC-051731** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051731.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051731.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051731.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051731.step3.purchase.json`
  - **TC-051732** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051732.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051732.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051732.step2.timeout-reversal.json`
  - **TC-051733** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051733.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051733.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051733.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051733.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051733.step4.timeout-reversal.json`
  - **TC-051734** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051734.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051734.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051734.step2.totals.json`
  - **TC-051736** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051736.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051737** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051737.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051738** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback — TC-051738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051738.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051665** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051665.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051666** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051666.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051667** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051667.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051668** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051668.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051669** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051669.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051671** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051671.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051672** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051672.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051676** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051676.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051677** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051677.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051678** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051678.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051679** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051679.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051679.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051679.step2.timeout-reversal.json`
  - **TC-051680** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051680.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051680.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051680.step2.timeout-reversal.json`
  - **TC-051681** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051681.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051681.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-051681.step2.split-tender.json`
  - **TC-051682** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051682.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051682.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051682.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-051682.step3.purchase.json`
  - **TC-051683** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051683.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051683.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051683.step2.timeout-reversal.json`
  - **TC-051684** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051684.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051684.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051684.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051684.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-051684.step4.timeout-reversal.json`
  - **TC-051685** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051685.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-051685.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051685.step2.totals.json`
  - **TC-051688** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051688.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051689** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051689.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051690** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051690.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051691** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051691.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051692** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051692.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051693** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051693.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051694** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-051694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051694.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051749** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051749.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051750** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051750.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051750.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051750.step2.totals.json`
  - **TC-051751** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-051751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051751.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051739** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051739.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051740** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip — TC-051740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051740.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051740.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051740.step2.totals.json`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051742** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051742.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051743** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051743.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051743.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051743.step2.totals.json`
  - **TC-051755** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051755.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
  - **TC-051758** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-051758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051758.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051752** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback — TC-051752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051752.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051753** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback — TC-051753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051753.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051753.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051753.step2.totals.json`
  - **TC-051754** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback — TC-051754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051754.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-051745** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051745.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-051746** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051746.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051746.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-051746.step2.totals.json`
  - **TC-051748** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe — TC-051748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-051748.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-051748.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-051748.step2.void-return.json`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
